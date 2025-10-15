/**
 * 数据库连接列表组件
 * 
 * 显示所有数据库连接
 */
import { DatabaseConnection } from '@/types/database'

interface DatabaseListProps {
  connections: DatabaseConnection[]
  onSelect: (connection: DatabaseConnection) => void
  onAdd: () => void
}

const DatabaseList = ({ connections, onSelect, onAdd }: DatabaseListProps) => {
  const getStatusBadge = (status: string) => {
    const styles = {
      active: 'bg-green-100 text-green-800',
      inactive: 'bg-gray-100 text-gray-800',
      error: 'bg-red-100 text-red-800',
    }
    const labels = {
      active: '活跃',
      inactive: '非活跃',
      error: '错误',
    }
    return (
      <span className={`px-2 py-1 text-xs rounded ${styles[status as keyof typeof styles]}`}>
        {labels[status as keyof typeof labels]}
      </span>
    )
  }

  return (
    <div>
      <div className="flex justify-between items-center mb-4">
        <h2 className="text-2xl font-bold">数据库连接</h2>
        <button
          onClick={onAdd}
          className="px-4 py-2 bg-blue-600 text-white rounded hover:bg-blue-700"
        >
          + 添加连接
        </button>
      </div>

      <div className="grid gap-4">
        {connections.length === 0 ? (
          <div className="text-center py-12 bg-gray-50 rounded-lg">
            <p className="text-gray-500">暂无数据库连接</p>
            <p className="text-sm text-gray-400 mt-2">点击上方"添加连接"按钮创建第一个连接</p>
          </div>
        ) : (
          connections.map((conn) => (
            <div
              key={conn.id}
              onClick={() => onSelect(conn)}
              className="p-5 bg-white rounded-lg shadow-md hover:shadow-lg cursor-pointer border-2 border-gray-200 hover:border-blue-400 transition-all duration-200"
            >
              <div className="flex justify-between items-start mb-3">
                <h3 className="text-xl font-bold text-gray-800">{conn.name}</h3>
                {getStatusBadge(conn.connection_status)}
              </div>
              
              {conn.description && (
                <p className="text-sm text-gray-600 mb-3 leading-relaxed">{conn.description}</p>
              )}
              
              <div className="bg-gray-50 rounded-md p-3 space-y-2 text-sm">
                <div className="flex items-center">
                  <span className="text-gray-500 w-16">主机:</span>
                  <span className="font-medium text-gray-800">{conn.host}:{conn.port}</span>
                </div>
                <div className="flex items-center">
                  <span className="text-gray-500 w-16">数据库:</span>
                  <span className="font-medium text-gray-800">{conn.database_name}</span>
                </div>
                <div className="flex items-center">
                  <span className="text-gray-500 w-16">用户:</span>
                  <span className="font-medium text-gray-800">{conn.username}</span>
                </div>
              </div>
              
              <div className="mt-3 text-xs text-gray-400">
                点击查看数据库结构
              </div>
            </div>
          ))
        )}
      </div>
    </div>
  )
}

export default DatabaseList

