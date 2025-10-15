/**
 * 数据库管理页面
 * 
 * 管理员管理数据库连接
 */
import { useState } from 'react'
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query'
import databaseService from '@/services/databaseService'
import DatabaseList from '@/components/database/DatabaseList'
import DatabaseForm from '@/components/database/DatabaseForm'
import SchemaViewer from '@/components/database/SchemaViewer'
import { DatabaseConnection, DatabaseConnectionCreate, DatabaseSchema } from '@/types/database'

const DatabaseManagementPage = () => {
  const [showForm, setShowForm] = useState(false)
  const [selectedDatabase, setSelectedDatabase] = useState<DatabaseConnection | null>(null)
  const [schema, setSchema] = useState<DatabaseSchema | null>(null)
  
  const queryClient = useQueryClient()

  // 获取所有连接
  const { data: connections = [], isLoading } = useQuery({
    queryKey: ['databases'],
    queryFn: () => databaseService.getConnections(),
  })

  // 创建连接
  const createMutation = useMutation({
    mutationFn: (data: DatabaseConnectionCreate) => databaseService.createConnection(data),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['databases'] })
      setShowForm(false)
      alert('数据库连接创建成功！')
    },
    onError: (error: any) => {
      alert(`创建失败: ${error.response?.data?.detail || error.message}`)
    },
  })

  const handleSelectDatabase = async (connection: DatabaseConnection) => {
    setSelectedDatabase(connection)
    
    try {
      const dbSchema = await databaseService.getSchema(connection.id)
      setSchema(dbSchema)
    } catch (error: any) {
      alert(`获取模式失败: ${error.response?.data?.detail || error.message}`)
    }
  }

  return (
    <div className="max-w-7xl mx-auto p-6">
      {/* 页面标题 */}
      <div className="mb-8 bg-gradient-to-r from-blue-500 to-blue-600 rounded-lg shadow-lg p-6 text-white">
        <h1 className="text-3xl font-bold mb-2">🗄️ 数据库连接管理</h1>
        <p className="text-blue-100">配置和管理ChatBI的数据库连接，查看数据库结构</p>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* 左侧：连接列表 */}
        <div className="space-y-4">
          {showForm ? (
            <div className="bg-white rounded-lg shadow-lg border-2 border-blue-200 p-6">
              <div className="flex justify-between items-center mb-4">
                <h3 className="text-xl font-bold text-gray-800">添加数据库连接</h3>
                <button
                  onClick={() => setShowForm(false)}
                  className="text-gray-400 hover:text-gray-600 text-2xl leading-none"
                  title="取消"
                >
                  ×
                </button>
              </div>
              <DatabaseForm
                onSubmit={(data) => createMutation.mutate(data)}
                onCancel={() => setShowForm(false)}
                isLoading={createMutation.isPending}
              />
            </div>
          ) : (
            <DatabaseList
              connections={connections}
              onSelect={handleSelectDatabase}
              onAdd={() => setShowForm(true)}
            />
          )}
        </div>

        {/* 右侧：模式查看器 */}
        <div className="space-y-4">
          {selectedDatabase && schema && (
            <div className="bg-white rounded-lg shadow-lg border-2 border-green-200 p-6">
              <div className="mb-4">
                <h3 className="text-xl font-bold text-gray-800 mb-1">
                  📋 {selectedDatabase.name}
                </h3>
                <p className="text-sm text-gray-500">数据库结构详情</p>
              </div>
              <SchemaViewer schema={schema} />
            </div>
          )}
          
          {selectedDatabase && !schema && (
            <div className="bg-white rounded-lg shadow-lg border-2 border-gray-200 p-12 text-center">
              <div className="animate-pulse">
                <div className="text-4xl mb-4">⏳</div>
                <p className="text-gray-500 font-medium">加载数据库结构中...</p>
              </div>
            </div>
          )}
          
          {!selectedDatabase && (
            <div className="bg-gradient-to-br from-gray-50 to-gray-100 rounded-lg border-2 border-dashed border-gray-300 p-12 text-center">
              <div className="text-6xl mb-4">👈</div>
              <p className="text-gray-600 font-medium text-lg mb-2">选择数据库连接</p>
              <p className="text-gray-400 text-sm">点击左侧的数据库连接卡片查看其结构</p>
            </div>
          )}
        </div>
      </div>
    </div>
  )
}

export default DatabaseManagementPage

