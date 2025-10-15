/**
 * 简单图表渲染器
 * 
 * 根据数据自动选择并渲染图表
 */
import ReactECharts from 'echarts-for-react'

interface SimpleChartRendererProps {
  data: Record<string, any>[]
  chartType?: 'table' | 'bar' | 'pie' | 'line'
}

const SimpleChartRenderer = ({ data, chartType }: SimpleChartRendererProps) => {
  if (!data || data.length === 0) {
    return null
  }

  // 自动推荐图表类型
  const recommendedType = chartType || autoRecommend(data)

  // 根据类型渲染图表
  switch (recommendedType) {
    case 'bar':
      return <BarChartView data={data} />
    case 'pie':
      return <PieChartView data={data} />
    case 'line':
      return <LineChartView data={data} />
    default:
      return null // 表格由QueryResults组件处理
  }
}

// 自动推荐图表类型
function autoRecommend(data: Record<string, any>[]): string {
  if (data.length === 0) return 'table'
  
  const keys = Object.keys(data[0])
  const firstRow = data[0]
  
  // 如果只有1-2列，且有数值，推荐饼图
  if (keys.length === 2) {
    const hasNumber = keys.some(k => typeof firstRow[k] === 'number')
    if (hasNumber) {
      return 'pie'
    }
  }
  
  // 如果有多行数据，推荐柱状图
  if (data.length > 1 && data.length < 50) {
    return 'bar'
  }
  
  return 'table'
}

// 柱状图
function BarChartView({ data }: { data: Record<string, any>[] }) {
  const keys = Object.keys(data[0])
  const categoryKey = keys[0]
  const valueKey = keys[1] || keys[0]
  
  const option = {
    title: {
      text: '查询结果',
      left: 'center',
      textStyle: { fontSize: 16 }
    },
    tooltip: {
      trigger: 'axis',
      axisPointer: { type: 'shadow' }
    },
    grid: {
      left: '3%',
      right: '4%',
      bottom: '3%',
      containLabel: true
    },
    xAxis: {
      type: 'category',
      data: data.map(row => row[categoryKey]),
      axisLabel: { rotate: 30, interval: 0 }
    },
    yAxis: {
      type: 'value'
    },
    series: [{
      name: valueKey,
      type: 'bar',
      data: data.map(row => row[valueKey]),
      itemStyle: {
        color: '#5470c6'
      }
    }]
  }
  
  return (
    <div className="bg-white p-4 rounded-lg shadow">
      <ReactECharts option={option} style={{ height: '400px' }} />
    </div>
  )
}

// 饼图
function PieChartView({ data }: { data: Record<string, any>[] }) {
  const keys = Object.keys(data[0])
  const nameKey = keys[0]
  const valueKey = keys[1] || keys[0]
  
  const option = {
    title: {
      text: '查询结果',
      left: 'center',
      textStyle: { fontSize: 16 }
    },
    tooltip: {
      trigger: 'item',
      formatter: '{b}: {c} ({d}%)'
    },
    legend: {
      orient: 'vertical',
      left: 'left'
    },
    series: [{
      name: valueKey,
      type: 'pie',
      radius: '60%',
      data: data.map(row => ({
        name: row[nameKey],
        value: row[valueKey]
      })),
      emphasis: {
        itemStyle: {
          shadowBlur: 10,
          shadowOffsetX: 0,
          shadowColor: 'rgba(0, 0, 0, 0.5)'
        }
      }
    }]
  }
  
  return (
    <div className="bg-white p-4 rounded-lg shadow">
      <ReactECharts option={option} style={{ height: '400px' }} />
    </div>
  )
}

// 折线图
function LineChartView({ data }: { data: Record<string, any>[] }) {
  const keys = Object.keys(data[0])
  const xKey = keys[0]
  const yKey = keys[1] || keys[0]
  
  const option = {
    title: {
      text: '查询结果趋势',
      left: 'center',
      textStyle: { fontSize: 16 }
    },
    tooltip: {
      trigger: 'axis'
    },
    grid: {
      left: '3%',
      right: '4%',
      bottom: '3%',
      containLabel: true
    },
    xAxis: {
      type: 'category',
      data: data.map(row => row[xKey]),
      boundaryGap: false
    },
    yAxis: {
      type: 'value'
    },
    series: [{
      name: yKey,
      type: 'line',
      data: data.map(row => row[yKey]),
      smooth: true,
      itemStyle: {
        color: '#5470c6'
      },
      areaStyle: {
        opacity: 0.3
      }
    }]
  }
  
  return (
    <div className="bg-white p-4 rounded-lg shadow">
      <ReactECharts option={option} style={{ height: '400px' }} />
    </div>
  )
}

export default SimpleChartRenderer

