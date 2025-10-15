/**
 * 查询相关类型定义
 */

export interface QueryExecuteRequest {
  question: string
  database_id: string
  session_id?: string
}

export interface QueryExecuteResponse {
  query_id: string
  semantic_query?: Record<string, any>
  generated_sql?: string
  results: Record<string, any>[]
  result_count: number
  execution_time_ms: number
  explanation?: string
}

export interface QuerySession {
  id: string
  user_id: string
  database_connection_id: string
  session_name?: string
  status: string
  started_at: string
  expires_at: string
}

export interface QueryRecordResponse {
  id: string
  user_id: string
  database_connection_id: string
  user_question: string
  generated_sql?: string
  execution_status: string
  result_rows?: number
  execution_time_ms?: number
  is_favorite: boolean
  created_at: string
}
