/**
 * 查询页面
 * 
 * 主查询界面，用户可以提出自然语言问题并查看结果
 */
import { useState, useEffect } from 'react'
import { useQuery as useReactQuery } from '@tanstack/react-query'
import QueryInput from '@/components/query/QueryInput'
import QueryResults from '@/components/query/QueryResults'
import DatabaseSelector from '@/components/query/DatabaseSelector'
import useQuery from '@/hooks/useQuery'
import databaseService from '@/services/databaseService'

const QueryPage = () => {
  const [selectedDatabaseId, setSelectedDatabaseId] = useState<string | null>(null)
  
  // 获取所有数据库连接
  const { data: connections = [] } = useReactQuery({
    queryKey: ['databases'],
    queryFn: () => databaseService.getConnections(),
  })
  
  // 自动选择第一个数据库
  useEffect(() => {
    if (!selectedDatabaseId && connections.length > 0) {
      setSelectedDatabaseId(connections[0].id)
    }
  }, [connections, selectedDatabaseId])
  
  const { executeQuery, currentResult, isLoading, error } = useQuery(selectedDatabaseId || '')

  return (
    <div className="max-w-7xl mx-auto p-6">
      {/* 页面标题 */}
      <div className="mb-8 bg-gradient-to-r from-purple-500 to-indigo-600 rounded-lg shadow-lg p-6 text-white">
        <h1 className="text-3xl font-bold mb-2">
          💬 自然语言查询
        </h1>
        <p className="text-purple-100">
          用自然语言提出数据问题，系统将自动生成SQL并执行查询
        </p>
      </div>

      {/* 数据库选择器 */}
      <DatabaseSelector
        selectedDatabaseId={selectedDatabaseId}
        onSelect={setSelectedDatabaseId}
      />

      {/* 查询输入 */}
      <QueryInput 
        onSubmit={executeQuery} 
        isLoading={isLoading} 
        disabled={!selectedDatabaseId}
      />

      {/* 错误提示 */}
      {error && (
        <div className="mb-6 p-4 bg-red-50 border border-red-200 rounded-lg">
          <p className="text-red-800">
            ❌ {error instanceof Error ? error.message : '查询失败'}
          </p>
        </div>
      )}

      {/* 查询结果 */}
      {currentResult && <QueryResults result={currentResult} />}

      {/* 使用提示 */}
      {!currentResult && !isLoading && (
        <div className="mt-12 text-center text-gray-500">
          <p className="mb-4">💡 尝试提问：</p>
          <div className="flex flex-col gap-2 items-center">
            <code className="bg-gray-100 px-4 py-2 rounded">显示总销售额</code>
            <code className="bg-gray-100 px-4 py-2 rounded">按区域分组显示销售数据</code>
            <code className="bg-gray-100 px-4 py-2 rounded">查询前10名客户</code>
          </div>
        </div>
      )}
    </div>
  )
}

export default QueryPage

