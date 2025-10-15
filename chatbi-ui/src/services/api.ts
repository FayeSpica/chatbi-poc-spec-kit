/**
 * Axios API客户端配置
 * 
 * 提供统一的HTTP请求接口，自动处理认证令牌和错误
 */
import axios from 'axios'

// 从环境变量获取API基础URL
const BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000/api/v1'

// 创建axios实例
const apiClient = axios.create({
  baseURL: BASE_URL,
  timeout: 120000,  // 120秒超时，适配AI查询处理时间
  headers: {
    'Content-Type': 'application/json',
  },
})

// 请求拦截器：自动添加认证令牌
apiClient.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('access_token')
    if (token) {
      config.headers.Authorization = `Bearer ${token}`
    }
    return config
  },
  (error) => {
    return Promise.reject(error)
  }
)

// 响应拦截器：处理错误
apiClient.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      // 令牌过期或无效，清除本地存储并跳转到登录页
      localStorage.removeItem('access_token')
      window.location.href = '/login'
    }
    return Promise.reject(error)
  }
)

export default apiClient

