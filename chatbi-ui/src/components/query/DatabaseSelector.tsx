/**
 * 数据库选择器组件
 * 
 * 允许用户选择要查询的数据库连接
 */
import { useQuery } from '@tanstack/react-query'
import databaseService from '@/services/databaseService'
import { DatabaseConnection } from '@/types/database'

interface DatabaseSelectorProps {
  selectedDatabaseId: string | null
  onSelect: (databaseId: string) => void
}

const DatabaseSelector = ({ selectedDatabaseId, onSelect }: DatabaseSelectorProps) => {
  // 获取所有数据库连接
  const { data: connections = [], isLoading } = useQuery({
    queryKey: ['databases'],
    queryFn: () => databaseService.getConnections(),
  })

  const selectedDb = connections.find(db => db.id === selectedDatabaseId)

  if (isLoading) {
    return (
      <div className="mb-6 p-4 bg-white rounded-lg shadow border-2 border-gray-200">
        <p className="text-gray-500 text-center">加载数据库连接...</p>
      </div>
    )
  }

  if (connections.length === 0) {
    return (
      <div className="mb-6 p-4 bg-yellow-50 border-2 border-yellow-300 rounded-lg">
        <div className="flex items-start gap-3">
          <span className="text-2xl">⚠️</span>
          <div>
            <p className="font-semibold text-yellow-800 mb-1">
              暂无可用的数据库连接
            </p>
            <p className="text-sm text-yellow-700">
              请先在"数据库管理"页面添加数据库连接
            </p>
          </div>
        </div>
      </div>
    )
  }

  return (
    <div className="mb-6">
      <label className="block text-sm font-semibold text-gray-700 mb-2">
        📊 选择数据库连接
      </label>
      
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-3">
        {connections.map((db) => (
          <button
            key={db.id}
            onClick={() => onSelect(db.id)}
            className={`
              text-left p-4 rounded-lg border-2 transition-all duration-200
              ${selectedDatabaseId === db.id
                ? 'border-blue-500 bg-blue-50 shadow-md'
                : 'border-gray-200 bg-white hover:border-blue-300 hover:shadow'
              }
            `}
          >
            <div className="flex items-start justify-between mb-2">
              <h3 className={`font-bold ${
                selectedDatabaseId === db.id ? 'text-blue-700' : 'text-gray-800'
              }`}>
                {db.name}
              </h3>
              {selectedDatabaseId === db.id && (
                <span className="text-blue-500 text-xl">✓</span>
              )}
            </div>
            
            <div className="text-xs space-y-1">
              <div className="text-gray-600">
                <span className="font-medium">数据库:</span> {db.database_name}
              </div>
              <div className="text-gray-600">
                <span className="font-medium">主机:</span> {db.host}:{db.port}
              </div>
            </div>
            
            <div className="mt-2">
              <span className={`
                inline-block px-2 py-1 text-xs rounded
                ${db.connection_status === 'active' 
                  ? 'bg-green-100 text-green-800' 
                  : 'bg-gray-100 text-gray-600'
                }
              `}>
                {db.connection_status === 'active' ? '✓ 活跃' : '○ 未激活'}
              </span>
            </div>
          </button>
        ))}
      </div>
      
      {selectedDb && (
        <div className="mt-3 p-3 bg-blue-50 border border-blue-200 rounded text-sm">
          <span className="font-semibold text-blue-800">当前选择: </span>
          <span className="text-blue-700">{selectedDb.name}</span>
          <span className="text-blue-600 ml-2">({selectedDb.database_name})</span>
        </div>
      )}
    </div>
  )
}

export default DatabaseSelector

