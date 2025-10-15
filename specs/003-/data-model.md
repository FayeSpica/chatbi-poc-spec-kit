# 数据模型：查询结果智能可视化

**日期**: 2025-10-15  
**目的**: 定义可视化功能的核心数据实体、关系和验证规则

## 实体概览

系统新增2个核心实体，扩展现有1个实体：

1. **新增实体**: VisualizationMetadata, UserVisualizationPreference
2. **扩展实体**: QueryRecord（添加可视化关联）

---

## 实体详细定义

### 1. VisualizationMetadata（可视化元数据）

**描述**: 存储每个查询结果的可视化相关信息，包括推荐的图表类型、用户选择的类型、自定义配置等

**字段**:

| 字段名 | 类型 | 必填 | 说明 | 验证规则 |
|--------|------|------|------|----------|
| id | UUID | 是 | 元数据唯一标识 | 自动生成 |
| query_record_id | UUID | 是 | 关联的查询记录 | 外键到QueryRecord |
| recommended_chart_type | String(50) | 是 | 推荐的图表类型 | "table", "line", "bar", "horizontal_bar", "pie", "scatter", "grouped_bar", "area" |
| selected_chart_type | String(50) | 是 | 用户选择的图表类型 | 同上枚举值 |
| recommendation_confidence | Float | 是 | 推荐置信度 | 0.0-1.0 |
| recommendation_reason | Text | 是 | 推荐理由（中文） | 最大500字符 |
| data_profile | JSON | 是 | 数据特征快照 | DataProfile结构 |
| custom_config | JSON | 否 | 用户自定义配置 | ChartConfiguration结构 |
| export_history | JSON | 否 | 导出历史记录 | ExportRecord数组 |
| created_at | DateTime | 是 | 创建时间 | 自动设置 |
| updated_at | DateTime | 是 | 更新时间 | 自动更新 |

**索引**:
- PRIMARY KEY (id)
- UNIQUE INDEX (query_record_id)  # 一对一关系
- INDEX (recommended_chart_type)
- INDEX (selected_chart_type)

**关系**:
- 一个VisualizationMetadata属于一个QueryRecord（一对一）

**业务规则**:
- recommended_chart_type由推荐引擎自动设置，不可手动修改
- selected_chart_type默认等于recommended_chart_type，用户切换后更新
- 如果用户选择的类型与推荐不同，记录用户偏好用于未来优化
- export_history记录所有导出操作（时间、格式、文件名）

**data_profile JSON结构**:
```json
{
  "field_count": 5,
  "row_count": 150,
  "field_types": {
    "date": "datetime",
    "region": "category",
    "sales": "numeric",
    "profit": "numeric",
    "product_name": "text"
  },
  "numeric_fields": ["sales", "profit"],
  "category_fields": ["region"],
  "datetime_fields": ["date"],
  "null_ratios": {"date": 0.0, "region": 0.02, "sales": 0.01},
  "unique_counts": {"region": 5, "product_name": 20},
  "is_percentage": false,
  "numeric_ranges": {
    "sales": {"min": 1000, "max": 50000, "mean": 15000},
    "profit": {"min": 100, "max": 10000, "mean": 3000}
  }
}
```

**custom_config JSON结构**:
```json
{
  "title": "2024年各区域销售额趋势",
  "color_scheme": "business_blue",
  "legend_position": "bottom",
  "axis_labels": {
    "x": "时间",
    "y": "销售额（元）"
  },
  "show_data_labels": false,
  "enable_zoom": true
}
```

**export_history JSON结构**:
```json
[
  {
    "timestamp": "2025-10-15T10:30:00Z",
    "format": "png",
    "filename": "销售额趋势_20251015.png",
    "file_size_kb": 245
  },
  {
    "timestamp": "2025-10-15T10:35:00Z",
    "format": "excel",
    "filename": "销售数据_20251015.xlsx",
    "file_size_kb": 52
  }
]
```

---

### 2. UserVisualizationPreference（用户可视化偏好）

**描述**: 存储用户的全局可视化偏好设置，用于个性化图表展示

**字段**:

| 字段名 | 类型 | 必填 | 说明 | 验证规则 |
|--------|------|------|------|----------|
| id | UUID | 是 | 偏好唯一标识 | 自动生成 |
| user_id | UUID | 是 | 用户 | 外键到User |
| default_color_scheme | String(50) | 是 | 默认颜色方案 | "business_blue", "warm", "cool", "high_contrast" |
| default_legend_position | String(20) | 是 | 默认图例位置 | "top", "bottom", "left", "right" |
| preferred_chart_types | JSON | 否 | 记住的图表类型偏好 | 键值对映射 |
| auto_export_format | String(20) | 否 | 自动导出格式 | "png", "csv", "excel", null |
| enable_animations | Boolean | 是 | 是否启用动画 | 默认true |
| mobile_optimization | Boolean | 是 | 移动设备优化 | 默认true |
| created_at | DateTime | 是 | 创建时间 | 自动设置 |
| updated_at | DateTime | 是 | 更新时间 | 自动更新 |

**索引**:
- PRIMARY KEY (id)
- UNIQUE INDEX (user_id)  # 一对一关系

**关系**:
- 一个UserVisualizationPreference属于一个User（一对一）

**业务规则**:
- 每个用户只有一条偏好记录
- 用户首次使用可视化功能时自动创建默认偏好
- preferred_chart_types根据用户历史选择自动更新

**preferred_chart_types JSON结构**:
```json
{
  "时间序列数据": "line",
  "区域销售对比": "bar",
  "产品占比": "pie",
  "销售额vs利润": "scatter"
}
```

**默认值**:
```python
DEFAULT_USER_PREFERENCE = {
  "default_color_scheme": "business_blue",
  "default_legend_position": "bottom",
  "preferred_chart_types": {},
  "auto_export_format": null,
  "enable_animations": True,
  "mobile_optimization": True
}
```

---

### 3. QueryRecord（扩展）

**描述**: 扩展现有QueryRecord实体，添加可视化元数据关联

**新增字段**:

| 字段名 | 类型 | 必填 | 说明 | 验证规则 |
|--------|------|------|------|----------|
| has_visualization | Boolean | 是 | 是否已生成可视化 | 默认false |

**新增关系**:
- 一个QueryRecord可以有一个VisualizationMetadata（一对一，可选）

**业务规则**:
- has_visualization标记用于快速查询哪些结果已可视化
- 当VisualizationMetadata创建时，自动设置为true

---

## 辅助数据结构（非数据库表）

### DataProfile（数据轮廓）

**描述**: 分析查询结果的统计特征，用于图表推荐

**TypeScript类型定义**:
```typescript
interface DataProfile {
  field_count: number;
  row_count: number;
  field_types: Record<string, 'datetime' | 'numeric' | 'category' | 'text'>;
  numeric_fields: string[];
  category_fields: string[];
  datetime_fields: string[];
  null_ratios: Record<string, number>;  // 0.0-1.0
  unique_counts: Record<string, number>;
  is_percentage: boolean;
  numeric_ranges?: Record<string, {
    min: number;
    max: number;
    mean: number;
    median?: number;
  }>;
  category_distributions?: Record<string, number>;  // 分类字段的值分布
}
```

**生成位置**: 前端（从查询结果计算）或后端（推荐API）

---

### ChartRecommendation（图表推荐）

**描述**: 推荐引擎返回的结果

**TypeScript类型定义**:
```typescript
interface ChartRecommendation {
  chart_type: ChartType;
  confidence: number;  // 0.0-1.0
  reason: string;  // 中文推荐理由
  alternative_types?: ChartType[];  // 可选的其他图表类型
  data_profile: DataProfile;  // 数据特征快照
}

type ChartType = 
  | 'table' 
  | 'line' 
  | 'bar' 
  | 'horizontal_bar' 
  | 'pie' 
  | 'scatter' 
  | 'grouped_bar' 
  | 'area';
```

---

### ChartConfiguration（图表配置）

**描述**: 图表的自定义配置参数

**TypeScript类型定义**:
```typescript
interface ChartConfiguration {
  title?: string;
  color_scheme: 'business_blue' | 'warm' | 'cool' | 'high_contrast';
  legend_position: 'top' | 'bottom' | 'left' | 'right';
  axis_labels?: {
    x?: string;
    y?: string;
  };
  show_data_labels?: boolean;
  enable_zoom?: boolean;
  enable_tooltip?: boolean;
  custom_colors?: string[];  // 自定义颜色数组
}
```

---

### ExportRecord（导出记录）

**描述**: 单次导出操作的记录

**TypeScript类型定义**:
```typescript
interface ExportRecord {
  timestamp: string;  // ISO 8601格式
  format: 'png' | 'csv' | 'excel';
  filename: string;
  file_size_kb: number;
  user_agent?: string;  // 浏览器信息
}
```

---

## 实体关系图（ERD）

```
┌──────────────┐
│     User     │
└──────┬───────┘
       │
       │ has one
       │
       ▼
┌──────────────────────────────┐
│UserVisualizationPreference   │
└──────────────────────────────┘

┌──────────────┐
│ QueryRecord  │ (现有实体)
└──────┬───────┘
       │
       │ has one
       │
       ▼
┌──────────────────────────┐
│ VisualizationMetadata    │
│ - recommended_chart_type │
│ - selected_chart_type    │
│ - recommendation_reason  │
│ - data_profile (JSON)    │
│ - custom_config (JSON)   │
│ - export_history (JSON)  │
└──────────────────────────┘
```

---

## 数据验证规则总结

### 跨实体验证

1. **外键完整性**: 所有外键必须指向有效的父记录
2. **一对一关系**: 
   - QueryRecord ↔ VisualizationMetadata（一个查询最多一个可视化元数据）
   - User ↔ UserVisualizationPreference（一个用户一个偏好配置）
3. **枚举值验证**: chart_type, color_scheme, legend_position必须是预定义值
4. **置信度范围**: recommendation_confidence必须在0.0-1.0之间

### 业务约束

1. **推荐一致性**: selected_chart_type初始值必须等于recommended_chart_type
2. **偏好学习**: 当用户手动切换图表类型时，更新UserVisualizationPreference.preferred_chart_types
3. **数据Profile完整性**: data_profile必须包含field_types, field_count, row_count字段
4. **导出历史**: export_history数组按时间倒序排列，最多保留最近50条记录

---

## 数据库迁移

使用Alembic管理数据库迁移：

```python
# 迁移示例：添加可视化元数据表
def upgrade():
    # 创建用户可视化偏好表
    op.create_table(
        'user_visualization_preferences',
        sa.Column('id', sa.UUID(), nullable=False),
        sa.Column('user_id', sa.UUID(), nullable=False),
        sa.Column('default_color_scheme', sa.String(50), nullable=False),
        sa.Column('default_legend_position', sa.String(20), nullable=False),
        sa.Column('preferred_chart_types', sa.JSON(), nullable=True),
        sa.Column('auto_export_format', sa.String(20), nullable=True),
        sa.Column('enable_animations', sa.Boolean(), default=True),
        sa.Column('mobile_optimization', sa.Boolean(), default=True),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.Column('updated_at', sa.DateTime(), nullable=False),
        sa.PrimaryKeyConstraint('id'),
        sa.ForeignKeyConstraint(['user_id'], ['users.id'], ondelete='CASCADE'),
        sa.UniqueConstraint('user_id')
    )
    
    # 创建可视化元数据表
    op.create_table(
        'visualization_metadata',
        sa.Column('id', sa.UUID(), nullable=False),
        sa.Column('query_record_id', sa.UUID(), nullable=False),
        sa.Column('recommended_chart_type', sa.String(50), nullable=False),
        sa.Column('selected_chart_type', sa.String(50), nullable=False),
        sa.Column('recommendation_confidence', sa.Float(), nullable=False),
        sa.Column('recommendation_reason', sa.Text(), nullable=False),
        sa.Column('data_profile', sa.JSON(), nullable=False),
        sa.Column('custom_config', sa.JSON(), nullable=True),
        sa.Column('export_history', sa.JSON(), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.Column('updated_at', sa.DateTime(), nullable=False),
        sa.PrimaryKeyConstraint('id'),
        sa.ForeignKeyConstraint(['query_record_id'], ['query_records.id'], ondelete='CASCADE'),
        sa.UniqueConstraint('query_record_id')
    )
    
    # 扩展QueryRecord表
    op.add_column('query_records', 
        sa.Column('has_visualization', sa.Boolean(), default=False))
    
    # 创建索引
    op.create_index('idx_viz_metadata_recommended_type', 
        'visualization_metadata', ['recommended_chart_type'])
    op.create_index('idx_viz_metadata_selected_type', 
        'visualization_metadata', ['selected_chart_type'])
```

**版本控制原则**:
- 每个模式变更创建新迁移
- 提供upgrade和downgrade路径
- 生产环境迁移需经过测试验证
- JSON字段使用适当的默认值

---

## 缓存策略

**Redis缓存**（可选，性能优化）:

```python
# 缓存推荐结果
cache_key = f"chart_recommendation:{query_record_id}"
ttl = 3600  # 1小时

# 缓存数据Profile
cache_key = f"data_profile:{query_record_id}"
ttl = 3600
```

**缓存失效**:
- 查询重新执行时清除缓存
- 用户修改自定义配置不影响缓存（仅影响前端状态）

---

## 下一步

- ✅ 数据模型定义完成
- → 创建API契约（contracts/visualization-api.yaml）
- → 编写快速入门指南（quickstart.md）

