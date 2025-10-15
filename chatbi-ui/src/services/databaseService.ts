/**
 * 数据库API服务
 * 
 * 处理数据库连接管理相关的API调用
 */
import apiClient from './api'
import {
  DatabaseConnection,
  DatabaseConnectionCreate,
  DatabaseSchema,
} from '@/types/database'

export const databaseService = {
  /**
   * 获取所有数据库连接
   */
  async getConnections(): Promise<DatabaseConnection[]> {
    const response = await apiClient.get<DatabaseConnection[]>('/databases')
    return response.data
  },

  /**
   * 创建数据库连接
   */
  async createConnection(data: DatabaseConnectionCreate): Promise<DatabaseConnection> {
    const response = await apiClient.post<DatabaseConnection>('/databases', data)
    return response.data
  },

  /**
   * 获取数据库连接详情
   */
  async getConnection(id: string): Promise<DatabaseConnection> {
    const response = await apiClient.get<DatabaseConnection>(`/databases/${id}`)
    return response.data
  },

  /**
   * 测试数据库连接
   */
  async testConnection(id: string): Promise<{ status: string; message: string }> {
    const response = await apiClient.post(`/databases/${id}/test`)
    return response.data
  },

  /**
   * 获取数据库模式
   */
  async getSchema(id: string): Promise<DatabaseSchema> {
    const response = await apiClient.get<DatabaseSchema>(`/databases/${id}/schema`)
    return response.data
  },
}

export default databaseService

