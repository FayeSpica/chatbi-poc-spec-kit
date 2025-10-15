/**
 * 查询API服务
 * 
 * 处理查询执行相关的API调用
 */
import apiClient from './api'
import { QueryExecuteRequest, QueryExecuteResponse, QuerySession } from '@/types/query'

export const queryService = {
  /**
   * 执行自然语言查询
   */
  async executeQuery(request: QueryExecuteRequest): Promise<QueryExecuteResponse> {
    const response = await apiClient.post<QueryExecuteResponse>(
      '/query/execute',
      request
    )
    return response.data
  },

  /**
   * 创建查询会话
   */
  async createSession(databaseId: string, sessionName?: string): Promise<QuerySession> {
    const response = await apiClient.post<QuerySession>(
      '/query/sessions',
      { database_id: databaseId, session_name: sessionName }
    )
    return response.data
  },

  /**
   * 获取会话详情
   */
  async getSession(sessionId: string): Promise<QuerySession> {
    const response = await apiClient.get<QuerySession>(
      `/query/sessions/${sessionId}`
    )
    return response.data
  },
}

export default queryService

