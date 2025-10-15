/**
 * 数据库连接相关类型定义
 */

export interface DatabaseConnection {
  id: string
  name: string
  description?: string
  host: string
  port: number
  database_name: string
  username: string
  connection_status: 'active' | 'inactive' | 'error'
  last_schema_sync?: string
  created_at: string
  updated_at: string
}

export interface DatabaseConnectionCreate {
  name: string
  description?: string
  host: string
  port: number
  database_name: string
  username: string
  password: string
}

export interface DatabaseSchema {
  tables: TableInfo[]
  relationships: any[]
}

export interface TableInfo {
  name: string
  columns: ColumnInfo[]
}

export interface ColumnInfo {
  name: string
  type: string
  nullable: boolean
  is_primary_key?: boolean
}

