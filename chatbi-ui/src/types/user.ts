/**
 * 用户相关类型定义
 */

export interface User {
  id: string
  username: string
  email: string
  role: 'reader' | 'admin'
  is_active: boolean
  created_at: string
  updated_at: string
}

export interface LoginRequest {
  username: string
  password: string
}

export interface TokenResponse {
  access_token: string
  refresh_token: string
  token_type: string
  expires_in: number
}

