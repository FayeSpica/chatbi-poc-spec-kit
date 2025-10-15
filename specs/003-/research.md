# 技术研究：查询结果智能可视化

**日期**: 2025-10-15  
**目的**: 为查询结果智能可视化功能的技术选型和架构决策提供研究支持

## 研究主题

### 1. 前端图表库选择

#### 决策：使用Apache ECharts 5.5+

**选择理由**:
- **功能完整**: 支持所有需求的图表类型（折线、柱状、饼、散点、分组柱状、面积、表格）
- **中文友好**: 由百度开源，对中文字符支持完美，无需特殊配置
- **性能优秀**: 基于Canvas渲染，支持大数据集（10,000+点）流畅渲染
- **响应式**: 内置响应式设计，自动适配移动设备
- **交互丰富**: 内置悬停提示、缩放、数据筛选等交互功能
- **导出友好**: 支持导出为PNG/SVG，与html2canvas配合导出图表
- **社区活跃**: 文档完善，中文文档详尽，社区问题快速响应

**实施方案**:
```typescript
// 使用echarts-for-react封装
import ReactECharts from 'echarts-for-react';

const LineChart: React.FC<LineChartProps> = ({ data, config }) => {
  const option = {
    title: { text: config.title, textStyle: { fontFamily: 'sans-serif' } },
    tooltip: { trigger: 'axis' },
    xAxis: { type: 'category', data: data.categories },
    yAxis: { type: 'value' },
    series: [{ type: 'line', data: data.values }]
  };
  
  return <ReactECharts option={option} notMerge={true} lazyUpdate={true} />;
};
```

**备选方案**:
- **Chart.js** (简单但功能有限，扩展性不如ECharts)
- **Recharts** (React专用，但大数据集性能较差)
- **D3.js** (灵活但学习曲线陡峭，开发周期长)
- **Plotly** (功能强大但体积大，加载慢)

**性能预期**:
- 1000个数据点渲染时间 <1秒
- 图表切换响应 <500ms
- 交互操作无卡顿
- 移动设备流畅运行

---

### 2. 图表推荐引擎设计

#### 决策：基于规则的推荐系统 + 数据特征分析

**选择理由**:
- **可解释性**: 规则明确，推荐理由可直接展示给用户
- **准确性**: 针对常见BI场景设计，准确率高
- **性能**: 规则匹配快速，响应时间 <500ms
- **可扩展**: 易于添加新规则或调整优先级

**推荐算法流程**:
```python
def recommend_chart_type(data_profile: DataProfile) -> ChartRecommendation:
    """
    基于数据特征推荐图表类型
    
    算法流程：
    1. 分析数据轮廓（字段类型、数量、分布）
    2. 按优先级应用推荐规则
    3. 计算置信度
    4. 生成推荐理由
    """
    # 规则1: 时间序列数据 → 折线图
    if has_datetime_field(data_profile) and has_numeric_field(data_profile):
        return ChartRecommendation(
            chart_type="line",
            confidence=0.9,
            reason="检测到时间序列数据，折线图可展示趋势变化"
        )
    
    # 规则2: 单维分类 + 数值 → 柱状图
    if has_single_category(data_profile) and has_numeric_aggregation(data_profile):
        return ChartRecommendation(
            chart_type="bar",
            confidence=0.85,
            reason="适合展示分类数据对比"
        )
    
    # 规则3: 占比数据 → 饼图
    if is_percentage_data(data_profile) and category_count <= 10:
        return ChartRecommendation(
            chart_type="pie",
            confidence=0.8,
            reason="占比数据适合用饼图展示各部分比例"
        )
    
    # 规则4: 两维分类 → 分组柱状图
    if has_two_categories(data_profile) and has_numeric_field(data_profile):
        return ChartRecommendation(
            chart_type="grouped_bar",
            confidence=0.75,
            reason="多维度数据对比，分组柱状图更清晰"
        )
    
    # 规则5: 两数值字段 → 散点图
    if numeric_field_count == 2 and not has_category(data_profile):
        return ChartRecommendation(
            chart_type="scatter",
            confidence=0.7,
            reason="适合探索两个变量之间的关系"
        )
    
    # 默认: 表格
    return ChartRecommendation(
        chart_type="table",
        confidence=0.6,
        reason="复杂数据结构，表格视图展示所有详情"
    )
```

**数据特征分析**:
```python
class DataProfile:
    """数据轮廓分析结果"""
    field_types: Dict[str, str]  # {field_name: type (datetime/numeric/category/text)}
    field_count: int              # 字段数量
    row_count: int                # 数据行数
    numeric_fields: List[str]     # 数值字段列表
    category_fields: List[str]    # 分类字段列表
    datetime_fields: List[str]    # 日期时间字段列表
    null_ratios: Dict[str, float] # 空值比例
    unique_counts: Dict[str, int] # 唯一值数量
    is_percentage: bool           # 是否为占比数据
```

**备选方案**:
- 机器学习模型（过度设计，POC阶段不需要）
- 启发式算法（复杂度高，规则即可满足需求）

---

### 3. 图表交互功能实现

#### 决策：利用ECharts内置交互能力 + 自定义事件处理

**实现策略**:

**1. 悬停提示（Tooltip）**:
```typescript
tooltip: {
  trigger: 'axis',  // 或 'item' (饼图)
  formatter: (params) => {
    // 自定义提示框内容（中文格式）
    return `${params.name}<br/>销售额: ¥${params.value.toLocaleString()}`;
  },
  backgroundColor: 'rgba(50, 50, 50, 0.8)',
  textStyle: { color: '#fff' }
}
```

**2. 图例交互（显示/隐藏数据系列）**:
```typescript
legend: {
  type: 'scroll',
  selectedMode: 'multiple',  // 允许多选
  orient: 'horizontal'
}
```

**3. 时间序列缩放**:
```typescript
dataZoom: [
  {
    type: 'slider',  // 滑块式缩放
    start: 0,
    end: 100
  },
  {
    type: 'inside',  // 鼠标滚轮/触摸缩放
    start: 0,
    end: 100
  }
]
```

**4. 表格排序**:
```typescript
// 使用TanStack Table（原React Table）
const table = useReactTable({
  data,
  columns,
  getCoreRowModel: getCoreRowModel(),
  getSortedRowModel: getSortedRowModel(),
  state: { sorting },
  onSortingChange: setSorting
});
```

**5. 移动设备触摸优化**:
```typescript
// ECharts自动支持触摸事件
// 额外配置
grid: {
  containLabel: true,  // 确保标签不被截断
  left: '10%',
  right: '10%'
}
```

---

### 4. 图表导出实现方案

#### 决策：客户端导出（PNG/CSV）+ 服务端导出（Excel）

**PNG导出（客户端）**:
```typescript
import html2canvas from 'html2canvas';

const exportChartAsPNG = async (chartRef: RefObject<HTMLDivElement>) => {
  const chartElement = chartRef.current;
  if (!chartElement) return;
  
  // 使用html2canvas截图
  const canvas = await html2canvas(chartElement, {
    backgroundColor: '#ffffff',
    scale: 2,  // 高分辨率
    logging: false
  });
  
  // 转换为Blob并下载
  canvas.toBlob((blob) => {
    const url = URL.createObjectURL(blob);
    const link = document.createElement('a');
    link.download = `图表_${new Date().toISOString()}.png`;
    link.href = url;
    link.click();
    URL.revokeObjectURL(url);
  });
};
```

**CSV导出（客户端）**:
```typescript
const exportDataAsCSV = (data: any[], headers: string[]) => {
  // 生成CSV内容（带BOM，确保中文正确显示）
  const BOM = '\uFEFF';
  const csvContent = [
    headers.join(','),
    ...data.map(row => headers.map(h => row[h]).join(','))
  ].join('\n');
  
  const blob = new Blob([BOM + csvContent], { type: 'text/csv;charset=utf-8;' });
  const url = URL.createObjectURL(blob);
  const link = document.createElement('a');
  link.download = `数据_${new Date().toISOString()}.csv`;
  link.href = url;
  link.click();
  URL.revokeObjectURL(url);
};
```

**Excel导出（服务端）**:
```python
from openpyxl import Workbook
from openpyxl.chart import LineChart, Reference
from io import BytesIO

def export_chart_to_excel(data: List[Dict], chart_config: Dict) -> BytesIO:
    """
    生成包含数据和图表的Excel文件
    """
    wb = Workbook()
    
    # 工作表1: 数据
    ws_data = wb.active
    ws_data.title = "数据"
    # 写入数据...
    
    # 工作表2: 图表
    ws_chart = wb.create_sheet("图表")
    chart = LineChart()  # 根据chart_config选择图表类型
    # 配置图表...
    ws_chart.add_chart(chart, "A1")
    
    # 保存到BytesIO
    buffer = BytesIO()
    wb.save(buffer)
    buffer.seek(0)
    return buffer
```

**选择理由**:
- PNG/CSV客户端导出：快速，无需服务器负载
- Excel服务端导出：复杂格式，需要openpyxl库支持

---

### 5. 图表配置存储方案

#### 决策：用户配置表 + 每个查询记录关联的可视化元数据

**数据模型**:
```python
# 用户全局图表配置偏好
class UserVisualizationPreference(Base):
    __tablename__ = "user_visualization_preferences"
    
    id = Column(UUID, primary_key=True)
    user_id = Column(UUID, ForeignKey("users.id"))
    default_color_scheme = Column(String)  # "business_blue", "warm", "cool"
    default_legend_position = Column(String)  # "top", "bottom", "left", "right"
    remembered_chart_types = Column(JSON)  # {"时间序列": "line", "分类对比": "bar"}
    
# 每个查询的可视化元数据
class VisualizationMetadata(Base):
    __tablename__ = "visualization_metadata"
    
    id = Column(UUID, primary_key=True)
    query_record_id = Column(UUID, ForeignKey("query_records.id"))
    recommended_chart_type = Column(String)  # "line", "bar", "pie"
    selected_chart_type = Column(String)  # 用户实际选择的类型
    recommendation_confidence = Column(Float)  # 0.0-1.0
    recommendation_reason = Column(Text)  # 推荐理由（中文）
    custom_config = Column(JSON)  # 自定义配置（标题、颜色等）
    data_profile = Column(JSON)  # 数据特征快照
    export_history = Column(JSON)  # 导出记录
```

**存储策略**:
- 用户偏好持久化存储（MySQL）
- 当前会话配置存储在前端状态（Zustand）
- 推荐结果缓存（Redis，key: query_id, TTL: 1小时）

---

### 6. 大数据集渲染优化

#### 决策：前端数据聚合 + ECharts数据抽样

**优化策略**:

**1. 数据聚合**（1000+ 数据点）:
```typescript
const aggregateData = (data: DataPoint[], threshold: number = 1000) => {
  if (data.length <= threshold) return data;
  
  // 按时间区间聚合（如按小时/天）
  const aggregated = /* 聚合逻辑 */;
  return aggregated;
};
```

**2. ECharts数据抽样**:
```typescript
series: [{
  type: 'line',
  data: largeDataset,
  sampling: 'lttb',  // Largest-Triangle-Three-Buckets算法
  large: true,       // 启用大数据模式
  largeThreshold: 2000
}]
```

**3. 虚拟滚动**（表格）:
```typescript
// 使用TanStack Virtual
import { useVirtualizer } from '@tanstack/react-virtual';

const rowVirtualizer = useVirtualizer({
  count: data.length,
  getScrollElement: () => parentRef.current,
  estimateSize: () => 35,  // 行高
  overscan: 10
});
```

**4. 懒加载**:
- 仅加载可视区域数据
- 滚动时动态加载更多

---

### 7. 响应式设计与移动优化

#### 决策：Tailwind CSS响应式类 + ECharts自适应配置

**实施方案**:

**1. 容器响应式**:
```tsx
<div className="w-full h-96 md:h-[600px] lg:h-[800px]">
  <ReactECharts 
    option={chartOption} 
    style={{ height: '100%', width: '100%' }}
  />
</div>
```

**2. 图表配置响应式**:
```typescript
const getResponsiveChartOption = (isMobile: boolean) => ({
  grid: {
    left: isMobile ? '5%' : '10%',
    right: isMobile ? '5%' : '10%',
    bottom: isMobile ? '15%' : '10%'
  },
  legend: {
    orient: isMobile ? 'horizontal' : 'vertical',
    bottom: isMobile ? 0 : 'center'
  },
  tooltip: {
    confine: true,  // 提示框限制在图表区域内
    textStyle: {
      fontSize: isMobile ? 12 : 14
    }
  }
});
```

**3. 触摸优化**:
```typescript
// ECharts默认支持触摸，额外配置
dataZoom: [{
  type: 'inside',
  zoomOnMouseWheel: false,  // 移动设备禁用鼠标滚轮
  moveOnMouseMove: false,
  moveOnMouseWheel: false
}]
```

---

### 8. 颜色方案与主题适配

#### 决策：预定义颜色方案 + 暗色/亮色模式适配

**颜色方案定义**:
```typescript
const colorSchemes = {
  business_blue: ['#5B8FF9', '#5AD8A6', '#5D7092', '#F6BD16', '#E86452'],
  warm: ['#FF6B6B', '#FFA07A', '#FFD93D', '#6BCF7F', '#4ECDC4'],
  cool: ['#4ECDC4', '#556270', '#FF6B6B', '#C7F464', '#1AAB9B'],
  high_contrast: ['#000000', '#FF0000', '#00FF00', '#0000FF', '#FFFF00']
};

const getChartTheme = (scheme: string, mode: 'light' | 'dark') => ({
  color: colorSchemes[scheme],
  backgroundColor: mode === 'dark' ? '#1a1a1a' : '#ffffff',
  textStyle: {
    color: mode === 'dark' ? '#ffffff' : '#333333'
  }
});
```

**暗色模式适配**:
```typescript
// 监听系统主题变化
const isDark = useMediaQuery('(prefers-color-scheme: dark)');

useEffect(() => {
  const theme = getChartTheme(userColorScheme, isDark ? 'dark' : 'light');
  setChartOption(prevOption => ({ ...prevOption, ...theme }));
}, [isDark, userColorScheme]);
```

---

### 9. 推荐理由生成

#### 决策：模板化中文描述

**实现方式**:
```python
RECOMMENDATION_REASONS = {
    "line": {
        "datetime_numeric": "检测到时间序列数据，折线图可清晰展示趋势变化",
        "trend_analysis": "数据呈现趋势特征，适合用折线图观察走势"
    },
    "bar": {
        "category_comparison": "分类数据对比，柱状图能直观展示差异",
        "ranking": "适合展示排名或大小对比"
    },
    "pie": {
        "percentage": "占比数据适合用饼图展示各部分比例",
        "composition": "展示整体构成，饼图一目了然"
    },
    "scatter": {
        "correlation": "探索两个变量之间的关系，散点图可揭示相关性",
        "distribution": "观察数据分布特征"
    },
    "table": {
        "complex_structure": "数据结构复杂，表格视图展示所有详情",
        "default": "默认表格视图，可查看完整数据"
    }
}

def generate_recommendation_reason(
    chart_type: str, 
    data_characteristics: List[str]
) -> str:
    """根据图表类型和数据特征生成推荐理由"""
    reasons = RECOMMENDATION_REASONS.get(chart_type, {})
    for char in data_characteristics:
        if char in reasons:
            return reasons[char]
    return reasons.get("default", "根据数据特征推荐")
```

---

### 10. 前端状态管理

#### 决策：Zustand轻量状态管理 + TanStack Query缓存

**状态设计**:
```typescript
interface VisualizationState {
  // 当前状态
  currentChartType: ChartType | null;
  recommendedChartType: ChartType | null;
  recommendation: ChartRecommendation | null;
  chartConfig: ChartConfiguration;
  
  // 用户偏好
  userPreferences: UserVisualizationPreference;
  
  // 操作
  setChartType: (type: ChartType) => void;
  setRecommendation: (rec: ChartRecommendation) => void;
  updateChartConfig: (config: Partial<ChartConfiguration>) => void;
  resetToDefault: () => void;
}

const useVisualizationStore = create<VisualizationState>((set) => ({
  currentChartType: null,
  recommendedChartType: null,
  recommendation: null,
  chartConfig: DEFAULT_CHART_CONFIG,
  userPreferences: {},
  
  setChartType: (type) => set({ currentChartType: type }),
  setRecommendation: (rec) => set({ 
    recommendation: rec,
    recommendedChartType: rec.chart_type,
    currentChartType: rec.chart_type
  }),
  updateChartConfig: (config) => set((state) => ({
    chartConfig: { ...state.chartConfig, ...config }
  })),
  resetToDefault: () => set({ 
    chartConfig: DEFAULT_CHART_CONFIG 
  })
}));
```

**API数据缓存**:
```typescript
const { data: recommendation } = useQuery({
  queryKey: ['chartRecommendation', queryId],
  queryFn: () => visualizationService.getRecommendation(queryId),
  staleTime: 60 * 60 * 1000,  // 1小时内不重新请求
  cacheTime: 60 * 60 * 1000
});
```

---

## 技术栈总结

### 前端（chatbi-ui扩展）
- **图表库**: Apache ECharts 5.5+ (图表渲染)
- **React封装**: echarts-for-react 3.0+
- **表格**: TanStack Table 8+ (高性能表格)
- **虚拟滚动**: TanStack Virtual 3+ (大数据集)
- **导出**: html2canvas 1.4+ (PNG导出), xlsx 0.18+ (Excel导出客户端)
- **状态管理**: Zustand (已有), TanStack Query (已有)
- **样式**: Tailwind CSS (已有)

### 后端（chatbi-server扩展）
- **数据分析**: pandas 2.0+ (数据轮廓分析)
- **Excel导出**: openpyxl 3.1+ (服务端Excel生成)
- **框架**: FastAPI (已有), SQLAlchemy (已有)
- **缓存**: Redis (已有)

### 测试
- **前端**: Vitest (单元测试), Playwright (E2E测试)
- **后端**: pytest (单元测试)

---

## 风险与缓解

### 风险1：大数据集渲染性能问题
- **缓解**: 
  - 数据聚合（超过1000点自动聚合）
  - ECharts数据抽样
  - 表格虚拟滚动
  - 异步渲染，不阻塞UI

### 风险2：图表推荐准确率不足
- **缓解**:
  - 基于常见BI场景设计规则
  - 允许用户手动切换
  - 记住用户偏好，持续优化
  - 提供推荐理由，增加透明度

### 风险3：导出功能浏览器兼容性
- **缓解**:
  - 使用成熟库（html2canvas, xlsx）
  - 提供服务端导出备选方案（Excel）
  - 在不支持的浏览器显示友好提示

### 风险4：移动设备图表可读性
- **缓解**:
  - 响应式图表配置
  - 字体大小自适应
  - 触摸交互优化
  - 横屏模式提示

---

## 下一步行动

1. ✅ 完成技术研究
2. → 创建数据模型（data-model.md）
3. → 定义API契约（contracts/visualization-api.yaml）
4. → 编写快速入门指南（quickstart.md）
5. → 更新AI代理上下文
6. → 生成任务清单（tasks.md）

