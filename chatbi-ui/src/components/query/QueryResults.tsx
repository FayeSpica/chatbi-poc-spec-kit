/**
 * 查询结果组件
 * 
 * 以表格和图表形式显示查询结果
 */
import { useState } from 'react'
import { QueryExecuteResponse } from '@/types/query'
import { ChartType } from '@/types/visualization'
import ChartRenderer from '@/components/visualization/ChartRenderer'
import ChartTypeSelector from '@/components/visualization/ChartTypeSelector'

interface QueryResultsProps {
  result: QueryExecuteResponse
}

const QueryResults = ({ result }: QueryResultsProps) => {
  const [chartType, setChartType] = useState<ChartType>(() => {
    // 智能推荐默认图表类型
    if (result.results.length <= 10 && Object.keys(result.results[0]).length === 2) {
      return 'pie'
    } else if (result.results.length > 1) {
      return 'bar'
    }
    return 'table'
  })
  
  if (!result || result.results.length === 0) {
    return (
      <div className="text-center py-8 text-gray-500">
        暂无结果
      </div>
    )
  }

  // 获取列名（从第一行数据）
  const columns = Object.keys(result.results[0])

  return (
    <div className="bg-white rounded-lg shadow overflow-hidden">
      {/* 查询信息 */}
      <div className="bg-gradient-to-r from-gray-50 to-gray-100 px-6 py-4 border-b">
        <div className="flex justify-between items-center mb-3">
          <div className="flex gap-6 text-sm">
            <div>
              <span className="text-gray-600">结果数量: </span>
              <span className="font-bold text-gray-800">{result.result_count} 行</span>
            </div>
            <div>
              <span className="text-gray-600">执行时间: </span>
              <span className="font-bold text-gray-800">{result.execution_time_ms} ms</span>
            </div>
          </div>
        </div>
        
        {/* 图表类型选择器 */}
        <div>
          <div className="text-xs text-gray-500 mb-2">选择图表类型:</div>
          <ChartTypeSelector
            currentType={chartType}
            onTypeChange={setChartType}
          />
        </div>
      </div>

      {/* SQL语句 */}
      {result.generated_sql && (
        <details className="bg-gray-50 px-4 py-2 border-b">
          <summary className="cursor-pointer text-sm text-gray-600 hover:text-gray-800">
            查看生成的SQL
          </summary>
          <pre className="mt-2 p-3 bg-gray-800 text-green-400 rounded text-xs overflow-x-auto">
            {result.generated_sql}
          </pre>
        </details>
      )}

      {/* 图表渲染区域 */}
      {chartType !== 'table' ? (
        <div className="p-6">
          <ChartRenderer 
            data={result.results} 
            chartType={chartType}
            title={`查询结果 - ${chartType === 'pie' ? '饼图' : chartType === 'bar' ? '柱状图' : chartType === 'line' ? '折线图' : '图表'}`}
          />
        </div>
      ) : (
        <>
      <div className="overflow-x-auto">
        <table className="min-w-full border-collapse">
          <thead>
            <tr className="bg-gradient-to-r from-blue-500 to-blue-600 text-white border-b-2 border-blue-700">
              {columns.map((column) => (
                <th
                  key={column}
                  className="px-6 py-4 text-left text-sm font-bold uppercase tracking-wider border-r border-blue-400 last:border-r-0"
                >
                  {column}
                </th>
              ))}
            </tr>
          </thead>
          <tbody>
            {result.results.map((row, rowIndex) => (
              <tr 
                key={rowIndex} 
                className={`border-b border-gray-200 hover:bg-blue-50 transition-colors ${
                  rowIndex % 2 === 0 ? 'bg-white' : 'bg-gray-50'
                }`}
              >
                {columns.map((column) => (
                  <td 
                    key={column} 
                    className="px-6 py-4 text-sm text-gray-900 border-r border-gray-200 last:border-r-0"
                  >
                    {row[column] !== null && row[column] !== undefined ? (
                      <span className="font-medium">{String(row[column])}</span>
                    ) : (
                      <span className="text-gray-400 italic">null</span>
                    )}
                  </td>
                ))}
              </tr>
            ))}
          </tbody>
        </table>
      </div>
      
      {/* 结果统计footer */}
      <div className="bg-gray-50 px-4 py-3 border-t text-sm text-gray-600 text-center">
        显示 {result.results.length} / {result.result_count} 条记录
      </div>
      </>
      )}
    </div>
  )
}

export default QueryResults

