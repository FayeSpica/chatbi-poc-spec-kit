/**
 * 导航栏组件
 * 
 * 显示应用导航菜单和用户信息
 */
import { Link } from 'react-router-dom'
import { useAuthStore } from '@/stores/authStore'

const Navigation = () => {
  const { user, isAuthenticated, logout } = useAuthStore()

  return (
    <nav className="bg-blue-600 text-white shadow-lg">
      <div className="container mx-auto px-4">
        <div className="flex justify-between items-center h-16">
          {/* Logo */}
          <Link to="/" className="text-xl font-bold">
            ChatBI
          </Link>

          {/* 导航链接 */}
          {isAuthenticated && (
            <div className="flex space-x-4">
              <Link to="/query" className="hover:text-blue-200">
                查询
              </Link>
              
              {user?.role === 'admin' && (
                <>
                  <Link to="/databases" className="hover:text-blue-200">
                    数据库
                  </Link>
                  <Link to="/semantic" className="hover:text-blue-200">
                    语义模型
                  </Link>
                </>
              )}
              
              <Link to="/history" className="hover:text-blue-200">
                历史
              </Link>
            </div>
          )}

          {/* 用户信息 */}
          <div className="flex items-center space-x-4">
            {isAuthenticated ? (
              <>
                <span className="text-sm">
                  {user?.username} ({user?.role === 'admin' ? '管理员' : '读者'})
                </span>
                <button
                  onClick={logout}
                  className="bg-blue-700 hover:bg-blue-800 px-4 py-2 rounded"
                >
                  退出
                </button>
              </>
            ) : (
              <Link to="/login" className="bg-blue-700 hover:bg-blue-800 px-4 py-2 rounded">
                登录
              </Link>
            )}
          </div>
        </div>
      </div>
    </nav>
  )
}

export default Navigation

