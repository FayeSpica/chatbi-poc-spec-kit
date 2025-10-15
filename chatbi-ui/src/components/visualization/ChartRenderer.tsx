/**
 * 统一图表渲染器
 * 
 * 根据图表类型渲染对应的图表
 */
import ReactECharts from 'echarts-for-react'
import { ChartType } from '@/types/visualization'
import * as echarts from 'echarts/core'

interface ChartRendererProps {
  data: Record<string, any>[]
  chartType: ChartType
  title?: string
}

const ChartRenderer = ({ data, chartType, title }: ChartRendererProps) => {
  if (!data || data.length === 0) {
    return (
      <div className="text-center py-12 text-gray-500">
        <div className="text-4xl mb-2">📊</div>
        <p>暂无数据</p>
      </div>
    )
  }

  const columns = Object.keys(data[0])
  
  // 根据类型渲染
  const option = generateChartOption(data, chartType, columns, title)
  
  if (!option) {
    return (
      <div className="text-center py-12 text-gray-500">
        <div className="text-4xl mb-2">⚠️</div>
        <p>此图表类型不适用于当前数据</p>
      </div>
    )
  }

  return (
    <div className="w-full">
      <ReactECharts 
        option={option} 
        style={{ height: '500px', width: '100%' }}
        opts={{ renderer: 'svg' }}
      />
    </div>
  )
}

// 生成图表配置
function generateChartOption(
  data: Record<string, any>[],
  chartType: ChartType,
  columns: string[],
  title?: string
): any {
  
  const chartTitle = title || '查询结果'
  
  switch (chartType) {
    case 'bar':
      return generateBarChart(data, columns, chartTitle)
    case 'horizontal-bar':
      return generateHorizontalBarChart(data, columns, chartTitle)
    case 'line':
      return generateLineChart(data, columns, chartTitle)
    case 'pie':
      return generatePieChart(data, columns, chartTitle)
    case 'area':
      return generateAreaChart(data, columns, chartTitle)
    default:
      return null
  }
}

// 柱状图
function generateBarChart(data: any[], columns: string[], title: string) {
  const xKey = columns[0]
  const yKey = columns[1] || columns[0]
  
  return {
    title: {
      text: title,
      left: 'center',
      textStyle: { fontSize: 18, fontWeight: 'bold' }
    },
    tooltip: {
      trigger: 'axis',
      axisPointer: { type: 'shadow' },
      formatter: '{b}: {c}'
    },
    grid: {
      left: '10%',
      right: '10%',
      bottom: '15%',
      top: '15%',
      containLabel: true
    },
    xAxis: {
      type: 'category',
      data: data.map(row => String(row[xKey])),
      axisLabel: {
        rotate: data.length > 10 ? 45 : 0,
        interval: 0,
        fontSize: 12
      }
    },
    yAxis: {
      type: 'value',
      axisLabel: { fontSize: 12 }
    },
    series: [{
      name: yKey,
      type: 'bar',
      data: data.map(row => row[yKey]),
      itemStyle: {
        color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
          { offset: 0, color: '#5470c6' },
          { offset: 1, color: '#91cc75' }
        ])
      },
      label: {
        show: data.length <= 20,
        position: 'top',
        fontSize: 10
      }
    }]
  }
}

// 水平柱状图
function generateHorizontalBarChart(data: any[], columns: string[], title: string) {
  const yKey = columns[0]
  const xKey = columns[1] || columns[0]
  
  return {
    title: {
      text: title,
      left: 'center',
      textStyle: { fontSize: 18, fontWeight: 'bold' }
    },
    tooltip: {
      trigger: 'axis',
      axisPointer: { type: 'shadow' }
    },
    grid: {
      left: '15%',
      right: '10%',
      bottom: '10%',
      top: '15%',
      containLabel: true
    },
    xAxis: {
      type: 'value'
    },
    yAxis: {
      type: 'category',
      data: data.map(row => String(row[yKey])),
      axisLabel: { fontSize: 12 }
    },
    series: [{
      name: xKey,
      type: 'bar',
      data: data.map(row => row[xKey]),
      itemStyle: {
        color: '#ee6666'
      }
    }]
  }
}

// 折线图
function generateLineChart(data: any[], columns: string[], title: string) {
  const xKey = columns[0]
  const yKey = columns[1] || columns[0]
  
  return {
    title: {
      text: title,
      left: 'center',
      textStyle: { fontSize: 18, fontWeight: 'bold' }
    },
    tooltip: {
      trigger: 'axis'
    },
    grid: {
      left: '10%',
      right: '10%',
      bottom: '10%',
      top: '15%',
      containLabel: true
    },
    xAxis: {
      type: 'category',
      data: data.map(row => String(row[xKey])),
      boundaryGap: false,
      axisLabel: {
        rotate: data.length > 10 ? 30 : 0,
        fontSize: 12
      }
    },
    yAxis: {
      type: 'value',
      axisLabel: { fontSize: 12 }
    },
    series: [{
      name: yKey,
      type: 'line',
      data: data.map(row => row[yKey]),
      smooth: true,
      symbol: 'circle',
      symbolSize: 8,
      itemStyle: {
        color: '#5470c6'
      },
      lineStyle: {
        width: 3
      }
    }]
  }
}

// 饼图
function generatePieChart(data: any[], columns: string[], title: string) {
  const nameKey = columns[0]
  const valueKey = columns[1] || columns[0]
  
  return {
    title: {
      text: title,
      left: 'center',
      textStyle: { fontSize: 18, fontWeight: 'bold' }
    },
    tooltip: {
      trigger: 'item',
      formatter: '{b}: {c} ({d}%)'
    },
    legend: {
      orient: 'vertical',
      left: 'left',
      top: 'middle',
      textStyle: { fontSize: 12 }
    },
    series: [{
      name: valueKey,
      type: 'pie',
      radius: ['40%', '70%'],  // 环形饼图
      center: ['60%', '50%'],
      data: data.map(row => ({
        name: String(row[nameKey]),
        value: row[valueKey]
      })),
      emphasis: {
        itemStyle: {
          shadowBlur: 10,
          shadowOffsetX: 0,
          shadowColor: 'rgba(0, 0, 0, 0.5)'
        }
      },
      label: {
        fontSize: 12,
        formatter: '{b}: {d}%'
      }
    }]
  }
}

// 面积图
function generateAreaChart(data: any[], columns: string[], title: string) {
  const xKey = columns[0]
  const yKey = columns[1] || columns[0]
  
  return {
    title: {
      text: title,
      left: 'center',
      textStyle: { fontSize: 18, fontWeight: 'bold' }
    },
    tooltip: {
      trigger: 'axis'
    },
    grid: {
      left: '10%',
      right: '10%',
      bottom: '10%',
      top: '15%',
      containLabel: true
    },
    xAxis: {
      type: 'category',
      data: data.map(row => String(row[xKey])),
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
      areaStyle: {
        color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
          { offset: 0, color: 'rgba(84, 112, 198, 0.8)' },
          { offset: 1, color: 'rgba(84, 112, 198, 0.1)' }
        ])
      },
      itemStyle: {
        color: '#5470c6'
      }
    }]
  }
}

export default ChartRenderer

