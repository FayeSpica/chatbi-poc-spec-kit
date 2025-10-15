/**
 * 查询自定义Hook
 * 
 * 封装查询执行逻辑
 */
import { useState } from 'react'
import { useMutation } from '@tanstack/react-query'
import queryService from '@/services/queryService'
import { QueryExecuteRequest, QueryExecuteResponse } from '@/types/query'

export const useQuery = (databaseId: string) => {
  const [currentResult, setCurrentResult] = useState<QueryExecuteResponse | null>(null)

  const executeMutation = useMutation({
    mutationFn: (question: string) => {
      const request: QueryExecuteRequest = {
        question,
        database_id: databaseId,
      }
      return queryService.executeQuery(request)
    },
    onSuccess: (data) => {
      setCurrentResult(data)
    },
  })

  const executeQuery = (question: string) => {
    executeMutation.mutate(question)
  }

  return {
    executeQuery,
    currentResult,
    isLoading: executeMutation.isPending,
    error: executeMutation.error,
    isError: executeMutation.isError,
  }
}

export default useQuery

