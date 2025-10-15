"""
Database Pydantic模式

定义数据库连接相关的请求和响应模式
"""
from typing import Optional, Dict, Any, List
from datetime import datetime
from pydantic import BaseModel, Field


class DatabaseConnectionCreate(BaseModel):
    """创建数据库连接请求模式"""
    name: str = Field(..., min_length=1, max_length=100)
    description: Optional[str] = None
    host: str
    port: int = Field(default=3306, ge=1, le=65535)
    database_name: str
    username: str
    password: str = Field(..., description="明文密码，将被加密存储")


class DatabaseConnectionUpdate(BaseModel):
    """更新数据库连接请求模式"""
    description: Optional[str] = None
    host: Optional[str] = None
    port: Optional[int] = Field(None, ge=1, le=65535)
    username: Optional[str] = None
    password: Optional[str] = None


class DatabaseConnectionResponse(BaseModel):
    """数据库连接响应模式"""
    id: str
    name: str
    description: Optional[str]
    host: str
    port: int
    database_name: str
    username: str
    connection_status: str
    last_schema_sync: Optional[datetime]
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


class TableInfo(BaseModel):
    """表信息模式"""
    name: str
    columns: List[Dict[str, Any]]


class DatabaseSchema(BaseModel):
    """数据库模式响应"""
    tables: List[TableInfo]
    relationships: List[Dict[str, Any]]


class ConnectionTestResponse(BaseModel):
    """连接测试响应"""
    status: str
    message: str

