/**
 * 可视化相关的TypeScript类型定义
 */

export type ChartType = 
  | 'table'      // 表格
  | 'bar'        // 柱状图
  | 'line'       // 折线图
  | 'pie'        // 饼图
  | 'scatter'    // 散点图
  | 'area'       // 面积图
  | 'horizontal-bar'  // 水平柱状图

export interface ChartRecommendation {
  type: ChartType
  confidence: number  // 0-1，推荐置信度
  reason: string      // 推荐理由
}

export interface ChartOption {
  type: ChartType
  name: string
  icon: string
  description: string
  available: boolean  // 是否适用于当前数据
}

export interface DataProfile {
  rowCount: number
  columnCount: number
  hasNumeric: boolean
  hasDate: boolean
  hasCategory: boolean
  numericColumns: string[]
  categoryColumns: string[]
  dateColumns: string[]
}

export interface VisualizationConfig {
  title?: string
  colorScheme?: string
  showLegend?: boolean
  showGrid?: boolean
}

