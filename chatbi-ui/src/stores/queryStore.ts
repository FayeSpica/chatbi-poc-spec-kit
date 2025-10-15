/**
 * 查询状态管理
 * 
 * 管理查询相关的UI状态
 */
import { create } from 'zustand'

export interface QueryResult {
  query_id: string
  generated_sql: string
  results: any[]
  result_count: number
  execution_time_ms: number
}

interface QueryState {
  currentResult: QueryResult | null
  isLoading: boolean
  error: string | null
  
  // Actions
  setResult: (result: QueryResult) => void
  setLoading: (loading: boolean) => void
  setError: (error: string | null) => void
  clearResult: () => void
}

export const useQueryStore = create<QueryState>((set) => ({
  currentResult: null,
  isLoading: false,
  error: null,
  
  setResult: (result) => set({ currentResult: result, isLoading: false, error: null }),
  setLoading: (loading) => set({ isLoading: loading }),
  setError: (error) => set({ error, isLoading: false }),
  clearResult: () => set({ currentResult: null, error: null }),
}))

