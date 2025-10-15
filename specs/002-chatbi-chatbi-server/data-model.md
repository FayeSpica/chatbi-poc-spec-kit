# 数据模型：ChatBI系统

**日期**: 2025-10-15  
**目的**: 定义ChatBI系统的核心数据实体、关系和验证规则

## 实体概览

系统包含8个核心实体，分为4个功能域：

1. **用户管理域**: User
2. **数据库管理域**: DatabaseConnection
3. **语义模型域**: SemanticEntity, SemanticAttribute, SemanticRelationship, CalculatedField
4. **查询管理域**: QuerySession, QueryRecord

---

## 实体详细定义

### 1. User（用户）

**描述**: 系统用户账户，支持两种角色（reader/admin）

**字段**:

| 字段名 | 类型 | 必填 | 说明 | 验证规则 |
|--------|------|------|------|----------|
| id | UUID | 是 | 用户唯一标识 | 自动生成 |
| username | String(50) | 是 | 用户名 | 3-50字符，字母数字下划线，唯一 |
| email | String(255) | 是 | 电子邮件 | 有效邮箱格式，唯一 |
| hashed_password | String(255) | 是 | 密码哈希 | bcrypt哈希值 |
| role | Enum | 是 | 用户角色 | "reader" 或 "admin" |
| is_active | Boolean | 是 | 是否激活 | 默认true |
| created_at | DateTime | 是 | 创建时间 | 自动设置 |
| updated_at | DateTime | 是 | 更新时间 | 自动更新 |

**索引**:
- PRIMARY KEY (id)
- UNIQUE INDEX (username)
- UNIQUE INDEX (email)
- INDEX (role)

**关系**:
- 一个用户可以有多个QuerySession
- 一个用户可以有多个QueryRecord

**业务规则**:
- 密码最小长度8字符
- 用户名不可更改（创建后）
- 角色变更需要admin权限
- 软删除（设置is_active=false，保留历史数据）

---

### 2. DatabaseConnection（数据库连接）

**描述**: MySQL数据库连接配置

**字段**:

| 字段名 | 类型 | 必填 | 说明 | 验证规则 |
|--------|------|------|------|----------|
| id | UUID | 是 | 连接唯一标识 | 自动生成 |
| name | String(100) | 是 | 连接名称 | 1-100字符，唯一 |
| description | Text | 否 | 连接描述 | 最大1000字符 |
| host | String(255) | 是 | 数据库主机 | 主机名或IP |
| port | Integer | 是 | 端口号 | 1-65535，默认3306 |
| database_name | String(100) | 是 | 数据库名 | 有效数据库名 |
| username | String(100) | 是 | 数据库用户名 | - |
| encrypted_password | String(500) | 是 | 加密密码 | AES加密存储 |
| schema_metadata | JSON | 否 | 模式元数据缓存 | 表、列、关系信息 |
| last_schema_sync | DateTime | 否 | 最后模式同步时间 | - |
| connection_status | Enum | 是 | 连接状态 | "active", "inactive", "error" |
| created_by | UUID | 是 | 创建者 | 外键到User |
| created_at | DateTime | 是 | 创建时间 | 自动设置 |
| updated_at | DateTime | 是 | 更新时间 | 自动更新 |

**索引**:
- PRIMARY KEY (id)
- UNIQUE INDEX (name)
- INDEX (created_by)
- INDEX (connection_status)

**关系**:
- 一个DatabaseConnection属于一个User（创建者）
- 一个DatabaseConnection可以有多个SemanticEntity
- 一个DatabaseConnection可以被多个QuerySession使用

**业务规则**:
- 密码使用AES-256加密存储
- 连接测试成功后才能保存
- 模式元数据自动刷新（每24小时或手动触发）
- 删除时检查是否有关联的语义实体

---

### 3. SemanticEntity（语义实体）

**描述**: 业务概念实体，映射到一个或多个数据库表

**字段**:

| 字段名 | 类型 | 必填 | 说明 | 验证规则 |
|--------|------|------|------|----------|
| id | UUID | 是 | 实体唯一标识 | 自动生成 |
| database_connection_id | UUID | 是 | 所属数据库连接 | 外键到DatabaseConnection |
| name | String(100) | 是 | 实体名称（业务名） | 1-100字符 |
| display_name | String(100) | 是 | 显示名称（中文） | 1-100字符 |
| description | Text | 否 | 实体描述 | 最大500字符 |
| source_table | String(100) | 是 | 源数据表名 | 有效表名 |
| synonyms | JSON | 否 | 同义词列表 | 字符串数组 |
| is_active | Boolean | 是 | 是否启用 | 默认true |
| created_by | UUID | 是 | 创建者 | 外键到User |
| created_at | DateTime | 是 | 创建时间 | 自动设置 |
| updated_at | DateTime | 是 | 更新时间 | 自动更新 |

**索引**:
- PRIMARY KEY (id)
- INDEX (database_connection_id)
- INDEX (source_table)
- INDEX (created_by)

**关系**:
- 一个SemanticEntity属于一个DatabaseConnection
- 一个SemanticEntity可以有多个SemanticAttribute
- 一个SemanticEntity可以参与多个SemanticRelationship

**业务规则**:
- name在同一数据库连接内唯一
- source_table必须在schema_metadata中存在
- 删除时级联删除关联的属性和关系

---

### 4. SemanticAttribute（语义属性）

**描述**: 实体的业务字段，映射到数据库列

**字段**:

| 字段名 | 类型 | 必填 | 说明 | 验证规则 |
|--------|------|------|------|----------|
| id | UUID | 是 | 属性唯一标识 | 自动生成 |
| semantic_entity_id | UUID | 是 | 所属语义实体 | 外键到SemanticEntity |
| name | String(100) | 是 | 属性名称（业务名） | 1-100字符 |
| display_name | String(100) | 是 | 显示名称（中文） | 1-100字符 |
| description | Text | 否 | 属性描述 | 最大500字符 |
| source_column | String(100) | 是 | 源数据列名 | 有效列名 |
| data_type | String(50) | 是 | 数据类型 | "string", "number", "date", "boolean"等 |
| is_aggregatable | Boolean | 是 | 是否可聚合 | 数值类型默认true |
| aggregation_functions | JSON | 否 | 支持的聚合函数 | ["sum", "avg", "count", "min", "max"] |
| synonyms | JSON | 否 | 同义词列表 | 字符串数组 |
| created_at | DateTime | 是 | 创建时间 | 自动设置 |
| updated_at | DateTime | 是 | 更新时间 | 自动更新 |

**索引**:
- PRIMARY KEY (id)
- INDEX (semantic_entity_id)
- INDEX (source_column)

**关系**:
- 一个SemanticAttribute属于一个SemanticEntity
- 一个SemanticAttribute可以被多个CalculatedField引用

**业务规则**:
- name在同一实体内唯一
- source_column必须在实体的源表中存在
- aggregation_functions仅对数值/日期类型有效

---

### 5. SemanticRelationship（语义关系）

**描述**: 实体间的业务关系，映射到数据库外键或逻辑关联

**字段**:

| 字段名 | 类型 | 必填 | 说明 | 验证规则 |
|--------|------|------|------|----------|
| id | UUID | 是 | 关系唯一标识 | 自动生成 |
| from_entity_id | UUID | 是 | 源实体 | 外键到SemanticEntity |
| to_entity_id | UUID | 是 | 目标实体 | 外键到SemanticEntity |
| relationship_type | Enum | 是 | 关系类型 | "one-to-one", "one-to-many", "many-to-one", "many-to-many" |
| from_column | String(100) | 是 | 源列名 | 源实体的列 |
| to_column | String(100) | 是 | 目标列名 | 目标实体的列 |
| name | String(100) | 是 | 关系名称（业务描述） | "订单的客户", "客户的订单" |
| created_by | UUID | 是 | 创建者 | 外键到User |
| created_at | DateTime | 是 | 创建时间 | 自动设置 |
| updated_at | DateTime | 是 | 更新时间 | 自动更新 |

**索引**:
- PRIMARY KEY (id)
- INDEX (from_entity_id)
- INDEX (to_entity_id)
- INDEX (created_by)

**关系**:
- 一个SemanticRelationship连接两个SemanticEntity

**业务规则**:
- from_entity和to_entity不能相同（暂不支持自关联）
- from_column和to_column数据类型必须兼容
- 关系命名应包含业务语义（如"客户的订单"）

---

### 6. CalculatedField（计算字段）

**描述**: 基于其他属性计算的虚拟字段

**字段**:

| 字段名 | 类型 | 必填 | 说明 | 验证规则 |
|--------|------|------|------|----------|
| id | UUID | 是 | 字段唯一标识 | 自动生成 |
| semantic_entity_id | UUID | 是 | 所属语义实体 | 外键到SemanticEntity |
| name | String(100) | 是 | 字段名称（业务名） | 1-100字符 |
| display_name | String(100) | 是 | 显示名称（中文） | 1-100字符 |
| description | Text | 否 | 字段描述 | 最大500字符 |
| expression | Text | 是 | 计算表达式 | SQL表达式或DSL |
| data_type | String(50) | 是 | 结果数据类型 | "string", "number", "date", "boolean"等 |
| dependent_attributes | JSON | 是 | 依赖的属性ID列表 | UUID数组 |
| created_by | UUID | 是 | 创建者 | 外键到User |
| created_at | DateTime | 是 | 创建时间 | 自动设置 |
| updated_at | DateTime | 是 | 更新时间 | 自动更新 |

**索引**:
- PRIMARY KEY (id)
- INDEX (semantic_entity_id)
- INDEX (created_by)

**关系**:
- 一个CalculatedField属于一个SemanticEntity
- 一个CalculatedField依赖多个SemanticAttribute

**业务规则**:
- name在同一实体内唯一
- expression必须通过语法验证
- 不允许循环依赖

**示例**:
```json
{
    "name": "total_amount",
    "display_name": "总金额",
    "expression": "quantity * unit_price",
    "data_type": "number",
    "dependent_attributes": ["attr_quantity_id", "attr_unit_price_id"]
}
```

---

### 7. QuerySession（查询会话）

**描述**: 用户的对话会话，维护多轮查询上下文

**字段**:

| 字段名 | 类型 | 必填 | 说明 | 验证规则 |
|--------|------|------|------|----------|
| id | UUID | 是 | 会话唯一标识 | 自动生成 |
| user_id | UUID | 是 | 用户 | 外键到User |
| database_connection_id | UUID | 是 | 使用的数据库连接 | 外键到DatabaseConnection |
| session_name | String(200) | 否 | 会话名称 | 用户可自定义 |
| context_data | JSON | 否 | 上下文数据 | 前文查询引用 |
| status | Enum | 是 | 会话状态 | "active", "closed", "expired" |
| started_at | DateTime | 是 | 开始时间 | 自动设置 |
| last_activity_at | DateTime | 是 | 最后活动时间 | 自动更新 |
| expires_at | DateTime | 是 | 过期时间 | started_at + 2小时 |

**索引**:
- PRIMARY KEY (id)
- INDEX (user_id)
- INDEX (database_connection_id)
- INDEX (status, expires_at)

**关系**:
- 一个QuerySession属于一个User
- 一个QuerySession使用一个DatabaseConnection
- 一个QuerySession可以有多个QueryRecord

**业务规则**:
- 会话空闲2小时后自动过期
- 每个用户最多10个活跃会话
- 关闭后不可重新打开

---

### 8. QueryRecord（查询记录）

**描述**: 单次查询的完整记录

**字段**:

| 字段名 | 类型 | 必填 | 说明 | 验证规则 |
|--------|------|------|------|----------|
| id | UUID | 是 | 记录唯一标识 | 自动生成 |
| session_id | UUID | 否 | 所属会话 | 外键到QuerySession，可为空 |
| user_id | UUID | 是 | 用户 | 外键到User |
| database_connection_id | UUID | 是 | 数据库连接 | 外键到DatabaseConnection |
| user_question | Text | 是 | 用户问题（自然语言） | 1-1000字符 |
| semantic_query | JSON | 否 | 语义查询DSL | YAML/JSON结构 |
| generated_sql | Text | 否 | 生成的SQL | 最大10000字符 |
| execution_status | Enum | 是 | 执行状态 | "pending", "success", "failed", "timeout" |
| result_rows | Integer | 否 | 结果行数 | 非负整数 |
| result_preview | JSON | 否 | 结果预览（前100行） | JSON数组 |
| error_message | Text | 否 | 错误消息 | 失败时填写 |
| execution_time_ms | Integer | 否 | 执行时间（毫秒） | 非负整数 |
| is_favorite | Boolean | 是 | 是否收藏 | 默认false |
| created_at | DateTime | 是 | 创建时间 | 自动设置 |

**索引**:
- PRIMARY KEY (id)
- INDEX (session_id)
- INDEX (user_id)
- INDEX (database_connection_id)
- INDEX (created_at DESC)
- INDEX (is_favorite, user_id)

**关系**:
- 一个QueryRecord可以属于一个QuerySession（独立查询时为空）
- 一个QueryRecord属于一个User
- 一个QueryRecord使用一个DatabaseConnection

**业务规则**:
- result_preview最多存储前100行
- 完整结果集不持久化（仅会话内缓存）
- 查询超过30秒自动超时
- 历史记录保留90天后归档

---

## 实体关系图（ERD）

```
┌─────────────┐
│    User     │
└──────┬──────┘
       │
       │ creates
       │
       ├──────────────────┐
       │                  │
       ▼                  ▼
┌──────────────────┐  ┌─────────────────┐
│DatabaseConnection│  │  QuerySession   │
└────────┬─────────┘  └────────┬────────┘
         │                     │
         │ has                 │ contains
         │                     │
         ├───────┐             │
         │       │             │
         ▼       ▼             ▼
 ┌───────────┐ ┌──────────────┐
 │Semantic   │ │ QueryRecord  │
 │Entity     │ └──────────────┘
 └─────┬─────┘
       │
       │ has
       │
       ├────────────────┬────────────────┐
       │                │                │
       ▼                ▼                ▼
┌────────────┐  ┌─────────────┐ ┌──────────────┐
│Semantic    │  │Semantic     │ │ Calculated   │
│Attribute   │  │Relationship │ │ Field        │
└────────────┘  └─────────────┘ └──────────────┘
```

---

## 数据验证规则总结

### 跨实体验证

1. **外键完整性**: 所有外键必须指向有效的父记录
2. **角色权限**: 仅admin可创建/修改DatabaseConnection, SemanticEntity等
3. **软删除**: User, SemanticEntity支持软删除（保留历史引用）
4. **级联规则**:
   - 删除DatabaseConnection → 检查SemanticEntity
   - 删除SemanticEntity → 级联删除Attributes, Relationships
   - 删除User → 保留其创建的记录（设置created_by=null）

### 业务约束

1. **并发限制**: 每用户最多5个活跃查询、10个活跃会话
2. **资源限制**: 查询结果≤10,000行，查询超时30秒
3. **数据保留**: QueryRecord保留90天，之后归档
4. **加密要求**: DatabaseConnection.encrypted_password使用AES-256

---

## 数据库选择理由

**MySQL 8.0+** 作为系统元数据存储：

- ✅ ACID事务保证数据一致性
- ✅ JSON字段支持（schema_metadata, context_data等）
- ✅ 成熟的ORM支持（SQLAlchemy）
- ✅ 复制和高可用方案成熟
- ✅ 与目标查询数据库同类型（简化部署）

**Redis** 作为会话缓存：

- ✅ 高性能键值存储
- ✅ 内置过期机制（会话超时）
- ✅ 简单的数据结构（无需复杂查询）

---

## 迁移策略

使用Alembic管理数据库迁移：

```python
# 初始迁移示例
def upgrade():
    # 创建用户表
    op.create_table(
        'users',
        sa.Column('id', sa.UUID(), nullable=False),
        sa.Column('username', sa.String(50), nullable=False),
        sa.Column('email', sa.String(255), nullable=False),
        sa.Column('hashed_password', sa.String(255), nullable=False),
        sa.Column('role', sa.Enum('reader', 'admin'), nullable=False),
        sa.Column('is_active', sa.Boolean(), default=True),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.Column('updated_at', sa.DateTime(), nullable=False),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('username'),
        sa.UniqueConstraint('email')
    )
    
    # 创建索引
    op.create_index('idx_users_role', 'users', ['role'])
```

**版本控制原则**:
- 每个模式变更创建新迁移
- 提供upgrade和downgrade路径
- 生产环境迁移需经过测试验证
- 大数据量表变更使用在线DDL

---

## 下一步

- ✅ 数据模型定义完成
- → 创建API契约（contracts/openapi.yaml）
- → 编写快速入门指南（quickstart.md）

