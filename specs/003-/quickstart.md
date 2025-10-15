# 查询结果可视化 快速入门指南

**功能**: 查询结果智能可视化  
**版本**: 1.0.0  
**更新日期**: 2025-10-15

本指南帮助开发人员快速实现查询结果可视化功能。

## 前置要求

**基于现有ChatBI系统**（002-chatbi-chatbi-server），需要先完成基础查询功能。

### 额外依赖

**前端** (chatbi-ui):
```json
{
  "echarts": "^5.5.0",
  "echarts-for-react": "^3.0.2",
  "html2canvas": "^1.4.1",
  "xlsx": "^0.18.5"
}
```

**后端** (chatbi-server):
```txt
pandas>=2.0.0
openpyxl>=3.1.0
```

## 快速启动

### 1. 安装依赖

**前端**:
```bash
cd chatbi-ui
npm install echarts echarts-for-react html2canvas xlsx
```

**后端**:
```bash
cd chatbi-server
pip install pandas openpyxl
```

### 2. 运行数据库迁移

```bash
cd chatbi-server
alembic revision --autogenerate -m "添加可视化元数据表"
alembic upgrade head
```

### 3. 启动服务

```bash
# 后端（如已运行，重启）
cd chatbi-server
uvicorn src.main:app --reload

# 前端（如已运行，重启）
cd chatbi-ui
npm run dev
```

### 4. 测试可视化功能

1. 执行一个查询（如"显示各区域销售额"）
2. 查看系统自动推荐的图表类型
3. 尝试切换不同图表类型
4. 导出图表为PNG或Excel

---

## 开发工作流

### 后端开发（TDD）

#### 1. 实现推荐引擎服务

**测试先行**:
```python
# tests/unit/services/test_chart_recommendation_service.py
import pytest
from src.services.chart_recommendation_service import ChartRecommendationService

def test_recommend_line_chart_for_timeseries():
    """测试时间序列数据推荐折线图"""
    service = ChartRecommendationService()
    
    data_profile = {
        "datetime_fields": ["date"],
        "numeric_fields": ["sales"],
        "row_count": 100
    }
    
    recommendation = service.recommend(data_profile)
    
    assert recommendation.chart_type == "line"
    assert recommendation.confidence >= 0.8
    assert "时间序列" in recommendation.reason

def test_recommend_bar_chart_for_categories():
    """测试分类数据推荐柱状图"""
    service = ChartRecommendationService()
    
    data_profile = {
        "category_fields": ["region"],
        "numeric_fields": ["sales"],
        "row_count": 5
    }
    
    recommendation = service.recommend(data_profile)
    
    assert recommendation.chart_type == "bar"
    assert recommendation.confidence >= 0.7
```

**实现服务**:
```python
# src/services/chart_recommendation_service.py
from typing import Dict
from src.schemas.visualization import ChartRecommendation, DataProfile

class ChartRecommendationService:
    """图表推荐引擎"""
    
    def recommend(self, data_profile: Dict) -> ChartRecommendation:
        """
        根据数据特征推荐图表类型
        
        规则优先级：
        1. 时间序列 → 折线图
        2. 单维分类 + 数值 → 柱状图
        3. 占比数据 → 饼图
        4. 默认 → 表格
        """
        # 规则1: 时间序列
        if self._has_datetime_field(data_profile) and \
           self._has_numeric_field(data_profile):
            return ChartRecommendation(
                chart_type="line",
                confidence=0.9,
                reason="检测到时间序列数据，折线图可展示趋势变化"
            )
        
        # 规则2: 分类数据
        if len(data_profile.get("category_fields", [])) == 1 and \
           self._has_numeric_field(data_profile):
            return ChartRecommendation(
                chart_type="bar",
                confidence=0.85,
                reason="适合展示分类数据对比"
            )
        
        # 默认: 表格
        return ChartRecommendation(
            chart_type="table",
            confidence=0.6,
            reason="默认表格视图，展示所有数据详情"
        )
    
    def _has_datetime_field(self, profile: Dict) -> bool:
        """检查是否有日期时间字段"""
        return len(profile.get("datetime_fields", [])) > 0
    
    def _has_numeric_field(self, profile: Dict) -> bool:
        """检查是否有数值字段"""
        return len(profile.get("numeric_fields", [])) > 0
```

#### 2. 添加API端点

```python
# src/api/visualization.py
from fastapi import APIRouter, Depends, HTTPException
from src.services.chart_recommendation_service import ChartRecommendationService
from src.schemas.visualization import ChartRecommendation

router = APIRouter(prefix="/query", tags=["visualization"])

@router.post("/{query_id}/visualization/recommend")
async def recommend_chart(
    query_id: str,
    service: ChartRecommendationService = Depends()
) -> ChartRecommendation:
    """获取图表推荐"""
    # 1. 获取查询结果
    query_record = await get_query_record(query_id)
    
    # 2. 分析数据特征
    data_profile = analyze_data_profile(query_record.results)
    
    # 3. 推荐图表
    recommendation = service.recommend(data_profile)
    
    # 4. 保存元数据
    await save_visualization_metadata(query_id, recommendation)
    
    return recommendation
```

---

### 前端开发

#### 1. 创建图表渲染组件

```tsx
// src/components/visualization/ChartRenderer.tsx
import React from 'react';
import ReactECharts from 'echarts-for-react';
import { ChartType, ChartData } from '@/types/visualization';

interface ChartRendererProps {
  type: ChartType;
  data: ChartData;
  config?: ChartConfiguration;
}

export const ChartRenderer: React.FC<ChartRendererProps> = ({ 
  type, 
  data, 
  config 
}) => {
  // 根据图表类型生成ECharts配置
  const getChartOption = () => {
    switch (type) {
      case 'line':
        return {
          title: { text: config?.title || '折线图' },
          tooltip: { trigger: 'axis' },
          xAxis: { type: 'category', data: data.categories },
          yAxis: { type: 'value' },
          series: [{ type: 'line', data: data.values }]
        };
      
      case 'bar':
        return {
          title: { text: config?.title || '柱状图' },
          tooltip: { trigger: 'axis' },
          xAxis: { type: 'category', data: data.categories },
          yAxis: { type: 'value' },
          series: [{ type: 'bar', data: data.values }]
        };
      
      case 'pie':
        return {
          title: { text: config?.title || '饼图' },
          tooltip: { trigger: 'item' },
          series: [{
            type: 'pie',
            data: data.values.map((v, i) => ({
              value: v,
              name: data.categories[i]
            }))
          }]
        };
      
      default:
        return {};
    }
  };
  
  return (
    <ReactECharts 
      option={getChartOption()} 
      style={{ height: '400px', width: '100%' }}
      notMerge={true}
      lazyUpdate={true}
    />
  );
};
```

#### 2. 创建图表类型切换器

```tsx
// src/components/visualization/ChartTypeSelector.tsx
import React from 'react';
import { ChartType } from '@/types/visualization';

const chartTypes: { type: ChartType; label: string; icon: string }[] = [
  { type: 'table', label: '表格', icon: '📊' },
  { type: 'line', label: '折线图', icon: '📈' },
  { type: 'bar', label: '柱状图', icon: '📊' },
  { type: 'pie', label: '饼图', icon: '🥧' },
  { type: 'scatter', label: '散点图', icon: '⚫' }
];

interface Props {
  current: ChartType;
  onChange: (type: ChartType) => void;
  disabled?: ChartType[];
}

export const ChartTypeSelector: React.FC<Props> = ({ 
  current, 
  onChange, 
  disabled = [] 
}) => {
  return (
    <div className="flex gap-2">
      {chartTypes.map(({ type, label, icon }) => (
        <button
          key={type}
          onClick={() => onChange(type)}
          disabled={disabled.includes(type)}
          className={`
            px-4 py-2 rounded
            ${current === type ? 'bg-blue-500 text-white' : 'bg-gray-200'}
            ${disabled.includes(type) ? 'opacity-50 cursor-not-allowed' : ''}
          `}
        >
          <span>{icon}</span>
          <span className="ml-2">{label}</span>
        </button>
      ))}
    </div>
  );
};
```

#### 3. 集成到查询页面

```tsx
// src/pages/QueryPage.tsx
import React, { useState } from 'react';
import { ChartRenderer } from '@/components/visualization/ChartRenderer';
import { ChartTypeSelector } from '@/components/visualization/ChartTypeSelector';
import { useChartRecommendation } from '@/hooks/useChartRecommendation';

export const QueryPage: React.FC = () => {
  const { recommendation, isLoading } = useChartRecommendation(queryId);
  const [selectedType, setSelectedType] = useState<ChartType>(
    recommendation?.chart_type || 'table'
  );
  
  return (
    <div>
      {/* 查询输入 */}
      <QueryInput onSubmit={handleQuery} />
      
      {/* 推荐说明 */}
      {recommendation && (
        <div className="bg-blue-50 p-4 rounded mb-4">
          <p>💡 推荐使用 <strong>{recommendation.chart_type}</strong></p>
          <p className="text-sm text-gray-600">{recommendation.reason}</p>
        </div>
      )}
      
      {/* 图表类型切换器 */}
      <ChartTypeSelector 
        current={selectedType}
        onChange={setSelectedType}
      />
      
      {/* 图表渲染器 */}
      <ChartRenderer 
        type={selectedType}
        data={queryData}
      />
    </div>
  );
};
```

---

## 常见任务

### 添加新的图表类型

1. 在`ChartType`枚举中添加新类型
2. 在`ChartRenderer`中添加对应的ECharts配置
3. 在推荐引擎中添加推荐规则（如需要）
4. 更新`ChartTypeSelector`图标和标签

### 自定义颜色方案

```typescript
// src/utils/chartThemes.ts
export const colorSchemes = {
  business_blue: ['#5B8FF9', '#5AD8A6', '#5D7092'],
  warm: ['#FF6B6B', '#FFA07A', '#FFD93D'],
  cool: ['#4ECDC4', '#556270', '#FF6B6B']
};

// 使用
option: {
  color: colorSchemes[config.color_scheme]
}
```

### 导出图表为PNG

```typescript
import html2canvas from 'html2canvas';

const exportAsPNG = async (chartRef: RefObject<HTMLDivElement>) => {
  const element = chartRef.current;
  if (!element) return;
  
  const canvas = await html2canvas(element, {
    backgroundColor: '#ffffff',
    scale: 2
  });
  
  canvas.toBlob((blob) => {
    const url = URL.createObjectURL(blob!);
    const link = document.createElement('a');
    link.download = `图表_${new Date().toISOString()}.png`;
    link.href = url;
    link.click();
    URL.revokeObjectURL(url);
  });
};
```

---

## 故障排查

### 问题：图表不显示

**检查**:
1. 确认ECharts已正确安装
2. 检查数据格式是否正确
3. 查看浏览器控制台错误

### 问题：中文乱码

**解决**:
```typescript
// 确保字体配置正确
textStyle: {
  fontFamily: 'sans-serif'  // 使用系统默认字体
}

// CSV导出添加BOM
const BOM = '\uFEFF';
const content = BOM + csvContent;
```

### 问题：大数据集渲染慢

**解决**:
```typescript
// 启用ECharts大数据模式
series: [{
  type: 'line',
  data: largeData,
  sampling: 'lttb',
  large: true,
  largeThreshold: 2000
}]
```

---

## 下一步

完成快速入门后，建议：

1. 查看[功能规格](./spec.md)了解所有用户故事
2. 查看[数据模型](./data-model.md)理解数据结构
3. 探索API文档: [contracts/visualization-api.yaml](./contracts/visualization-api.yaml)
4. 运行`/speckit.tasks`生成详细任务清单

**祝开发愉快！** 📊🚀

