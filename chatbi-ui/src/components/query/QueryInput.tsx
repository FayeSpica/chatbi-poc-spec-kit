/**
 * 查询输入组件
 * 
 * 提供自然语言问题输入界面
 */
import { useState } from 'react'

interface QueryInputProps {
  onSubmit: (question: string) => void
  isLoading?: boolean
  disabled?: boolean
}

const QueryInput = ({ onSubmit, isLoading = false, disabled = false }: QueryInputProps) => {
  const [question, setQuestion] = useState('')

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault()
    if (question.trim()) {
      onSubmit(question.trim())
      setQuestion('') // 清空输入
    }
  }

  return (
    <form onSubmit={handleSubmit} className="mb-6">
      <div className="flex gap-3">
        <input
          type="text"
          value={question}
          onChange={(e) => setQuestion(e.target.value)}
          placeholder={disabled ? "请先选择数据库连接" : "输入您的问题，例如：今年的总销售额是多少？"}
          className="flex-1 px-5 py-4 text-lg border-2 border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-purple-500 focus:border-purple-500 disabled:bg-gray-100 disabled:text-gray-400 transition-all"
          disabled={isLoading || disabled}
        />
        <button
          type="submit"
          disabled={isLoading || disabled || !question.trim()}
          className="px-8 py-4 bg-gradient-to-r from-purple-600 to-indigo-600 text-white text-lg font-semibold rounded-lg hover:from-purple-700 hover:to-indigo-700 disabled:opacity-50 disabled:cursor-not-allowed shadow-md hover:shadow-lg transition-all duration-200"
        >
          {isLoading ? (
            <span className="flex items-center gap-2">
              <span className="animate-spin">⚡</span>
              查询中...
            </span>
          ) : (
            '🔍 查询'
          )}
        </button>
      </div>
      
      {disabled && (
        <p className="mt-2 text-sm text-gray-500 italic">
          💡 提示：请先在上方选择一个数据库连接
        </p>
      )}
    </form>
  )
}

export default QueryInput

