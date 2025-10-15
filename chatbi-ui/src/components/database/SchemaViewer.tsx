/**
 * 数据库模式查看器组件
 * 
 * 展示数据库表和列信息
 */
import { DatabaseSchema } from '@/types/database'

interface SchemaViewerProps {
  schema: DatabaseSchema
}

const SchemaViewer = ({ schema }: SchemaViewerProps) => {
  return (
    <div className="space-y-4">
      <h3 className="text-lg font-semibold">数据库模式</h3>
      
      <div className="text-sm text-gray-600 mb-4">
        共 {schema.tables.length} 个表，{schema.relationships.length} 个关系
      </div>

      <div className="space-y-4">
        {schema.tables.map((table) => (
          <details key={table.name} className="bg-white rounded-lg shadow-md border-2 border-gray-300 overflow-hidden">
            <summary className="px-5 py-4 cursor-pointer bg-gradient-to-r from-indigo-500 to-indigo-600 hover:from-indigo-600 hover:to-indigo-700 text-white font-bold text-lg list-none transition-all duration-200">
              <span className="flex items-center justify-between">
                <span>📊 {table.name}</span>
                <span className="bg-white/20 px-3 py-1 rounded-full text-sm">
                  {table.columns.length} 列
                </span>
              </span>
            </summary>
            
            <div className="px-4 pb-4">
              <div className="overflow-x-auto">
                <table className="min-w-full text-sm border-collapse">
                  <thead>
                    <tr className="bg-gray-100 border-b-2 border-gray-300">
                      <th className="px-4 py-3 text-left font-semibold text-gray-700 border-r border-gray-300">列名</th>
                      <th className="px-4 py-3 text-left font-semibold text-gray-700 border-r border-gray-300">类型</th>
                      <th className="px-4 py-3 text-left font-semibold text-gray-700 border-r border-gray-300">可空</th>
                      <th className="px-4 py-3 text-left font-semibold text-gray-700">主键</th>
                    </tr>
                  </thead>
                  <tbody>
                    {table.columns.map((column, index) => (
                      <tr 
                        key={column.name}
                        className={`border-b border-gray-200 hover:bg-blue-50 transition-colors ${
                          index % 2 === 0 ? 'bg-white' : 'bg-gray-50'
                        }`}
                      >
                        <td className="px-4 py-3 font-mono text-gray-900 border-r border-gray-200 font-medium">
                          {column.name}
                        </td>
                        <td className="px-4 py-3 text-gray-700 border-r border-gray-200">
                          <span className="px-2 py-1 bg-blue-100 text-blue-800 rounded text-xs font-medium">
                            {column.type}
                          </span>
                        </td>
                        <td className="px-4 py-3 text-center border-r border-gray-200">
                          {column.nullable ? (
                            <span className="text-green-600">✓ 是</span>
                          ) : (
                            <span className="text-red-600">✗ 否</span>
                          )}
                        </td>
                        <td className="px-4 py-3 text-center">
                          {column.is_primary_key && (
                            <span className="text-yellow-600 text-lg" title="主键">🔑</span>
                          )}
                        </td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            </div>
          </details>
        ))}
      </div>
    </div>
  )
}

export default SchemaViewer

