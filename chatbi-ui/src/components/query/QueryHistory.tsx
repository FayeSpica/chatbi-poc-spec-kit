/**
 * 查询历史组件
 */
import { QueryRecordResponse } from '@/types/query'

interface QueryHistoryProps {
  records: QueryRecordResponse[]
  onSelectQuery: (record: QueryRecordResponse) => void
}

const QueryHistory = ({ records, onSelectQuery }: QueryHistoryProps) => {
  return (
    <div className="space-y-2">
      {records.map((record) => (
        <div
          key={record.id}
          onClick={() => onSelectQuery(record)}
          className="p-3 bg-white rounded border hover:border-blue-500 cursor-pointer"
        >
          <div className="font-medium text-sm">{record.user_question}</div>
          <div className="text-xs text-gray-500 mt-1">
            {new Date(record.created_at).toLocaleString('zh-CN')}
          </div>
        </div>
      ))}
    </div>
  )
}

export default QueryHistory

