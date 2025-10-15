/**
 * ChatBI UI - 根组件
 */
import { BrowserRouter, Routes, Route, Navigate } from 'react-router-dom'
import { QueryClient, QueryClientProvider } from '@tanstack/react-query'
import LoginPage from '@/pages/LoginPage'
import QueryPage from '@/pages/QueryPage'
import DatabaseManagementPage from '@/pages/DatabaseManagementPage'
import ProtectedRoute from '@/components/auth/ProtectedRoute'
import Layout from '@/components/common/Layout'

// 创建QueryClient实例
const queryClient = new QueryClient({
  defaultOptions: {
    queries: {
      staleTime: 5 * 60 * 1000, // 5分钟
      retry: 1,
    },
  },
})

function App() {
  return (
    <QueryClientProvider client={queryClient}>
      <BrowserRouter>
        <Routes>
          {/* 公开路由 */}
          <Route path="/login" element={<LoginPage />} />
          
          {/* 受保护路由 */}
          <Route path="/" element={
            <ProtectedRoute>
              <Layout>
                <Navigate to="/query" replace />
              </Layout>
            </ProtectedRoute>
          } />
          
          <Route path="/query" element={
            <ProtectedRoute>
              <Layout>
                <QueryPage />
              </Layout>
            </ProtectedRoute>
          } />
          
          {/* 管理员路由 */}
          <Route path="/databases" element={
            <ProtectedRoute requireAdmin={true}>
              <Layout>
                <DatabaseManagementPage />
              </Layout>
            </ProtectedRoute>
          } />
          
          <Route path="/semantic" element={
            <ProtectedRoute requireAdmin={true}>
              <Layout>
                <div>语义模型（用户故事4）</div>
              </Layout>
            </ProtectedRoute>
          } />
          
          <Route path="/history" element={
            <ProtectedRoute>
              <Layout>
                <div>查询历史（用户故事5）</div>
              </Layout>
            </ProtectedRoute>
          } />
        </Routes>
      </BrowserRouter>
    </QueryClientProvider>
  )
}

export default App

