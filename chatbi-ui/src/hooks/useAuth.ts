/**
 * 认证自定义Hook
 * 
 * 封装认证相关的业务逻辑
 */
import { useNavigate } from 'react-router-dom'
import { useAuthStore } from '@/stores/authStore'
import authService from '@/services/authService'

export const useAuth = () => {
  const { user, isAuthenticated, setAuth, logout: storeLogout } = useAuthStore()
  const navigate = useNavigate()

  const login = async (username: string, password: string) => {
    // 调用登录API
    const tokenResponse = await authService.login({ username, password })
    
    // 获取用户信息
    const userInfo = await authService.getCurrentUser()
    
    // 保存认证状态
    setAuth(userInfo, tokenResponse.access_token)
    
    return userInfo
  }

  const logout = () => {
    storeLogout()
    navigate('/login')
  }

  const checkAuth = async () => {
    if (!isAuthenticated) {
      return false
    }
    
    try {
      // 验证令牌是否仍然有效
      await authService.getCurrentUser()
      return true
    } catch (error) {
      // 令牌无效，清除认证状态
      logout()
      return false
    }
  }

  return {
    user,
    isAuthenticated,
    login,
    logout,
    checkAuth,
  }
}

export default useAuth

