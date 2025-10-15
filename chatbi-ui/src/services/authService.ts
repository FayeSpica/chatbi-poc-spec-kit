/**
 * 认证API服务
 * 
 * 处理登录、登出等认证相关的API调用
 */
import apiClient from './api'
import { LoginRequest, TokenResponse, User } from '@/types/user'

export const authService = {
  /**
   * 用户登录
   */
  async login(credentials: LoginRequest): Promise<TokenResponse> {
    const response = await apiClient.post<TokenResponse>(
      '/auth/login',
      credentials
    )
    return response.data
  },

  /**
   * 获取当前用户信息
   */
  async getCurrentUser(): Promise<User> {
    const response = await apiClient.get<User>('/users/me')
    return response.data
  },

  /**
   * 刷新令牌
   */
  async refreshToken(refreshToken: string): Promise<TokenResponse> {
    const response = await apiClient.post<TokenResponse>(
      '/auth/refresh',
      { refresh_token: refreshToken }
    )
    return response.data
  },
}

export default authService

