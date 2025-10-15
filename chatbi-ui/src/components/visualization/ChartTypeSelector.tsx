/**
 * 图表类型切换器组件
 * 
 * 允许用户在不同图表类型之间切换
 */
import { ChartType, ChartOption } from '@/types/visualization'

interface ChartTypeSelectorProps {
  currentType: ChartType
  onTypeChange: (type: ChartType) => void
  availableTypes?: ChartType[]
}

const ChartTypeSelector = ({ 
  currentType, 
  onTypeChange,
  availableTypes 
}: ChartTypeSelectorProps) => {
  
  const allChartOptions: ChartOption[] = [
    {
      type: 'table',
      name: '表格',
      icon: '📋',
      description: '详细数据表格',
      available: true
    },
    {
      type: 'bar',
      name: '柱状图',
      icon: '📊',
      description: '分类对比',
      available: true
    },
    {
      type: 'line',
      name: '折线图',
      icon: '📈',
      description: '趋势分析',
      available: true
    },
    {
      type: 'pie',
      name: '饼图',
      icon: '🥧',
      description: '占比分析',
      available: true
    },
    {
      type: 'area',
      name: '面积图',
      icon: '📉',
      description: '趋势填充',
      available: true
    },
    {
      type: 'horizontal-bar',
      name: '条形图',
      icon: '📊',
      description: '水平对比',
      available: true
    }
  ]

  // 如果提供了可用类型列表，则过滤
  const chartOptions = availableTypes
    ? allChartOptions.filter(opt => availableTypes.includes(opt.type))
    : allChartOptions

  return (
    <div className="flex gap-2 flex-wrap">
      {chartOptions.map((option) => (
        <button
          key={option.type}
          onClick={() => option.available && onTypeChange(option.type)}
          disabled={!option.available}
          className={`
            px-4 py-2 rounded-lg border-2 transition-all duration-200 text-sm font-medium
            ${currentType === option.type
              ? 'border-blue-500 bg-blue-50 text-blue-700 shadow-md'
              : option.available
                ? 'border-gray-300 bg-white text-gray-700 hover:border-blue-300 hover:bg-blue-50'
                : 'border-gray-200 bg-gray-100 text-gray-400 cursor-not-allowed'
            }
          `}
          title={option.description}
        >
          <span className="mr-1">{option.icon}</span>
          {option.name}
        </button>
      ))}
    </div>
  )
}

export default ChartTypeSelector

