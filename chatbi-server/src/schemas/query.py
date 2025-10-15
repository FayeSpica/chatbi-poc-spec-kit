"""
Query Pydantic模式

定义查询相关的请求和响应模式
"""
from typing import Optional, List, Dict, Any
from datetime import datetime
from pydantic import BaseModel, Field


class QueryExecuteRequest(BaseModel):
    """执行查询请求模式"""
    question: str = Field(..., min_length=1, max_length=1000, description="自然语言问题")
    database_id: str = Field(..., description="数据库连接ID")
    session_id: Optional[str] = Field(None, description="会话ID（用于上下文）")


class QueryExecuteResponse(BaseModel):
    """执行查询响应模式"""
    query_id: str
    semantic_query: Optional[Dict[str, Any]] = None
    generated_sql: Optional[str] = None
    results: List[Dict[str, Any]]
    result_count: int
    execution_time_ms: int
    explanation: Optional[str] = None


class SessionCreateRequest(BaseModel):
    """创建会话请求"""
    database_id: str
    session_name: Optional[str] = None


class SessionResponse(BaseModel):
    """会话响应模式"""
    id: str
    user_id: str
    database_connection_id: str
    session_name: Optional[str]
    status: str
    started_at: datetime
    expires_at: datetime
    
    class Config:
        from_attributes = True


class QueryRecordResponse(BaseModel):
    """查询记录响应模式"""
    id: str
    user_id: str
    database_connection_id: str
    user_question: str
    generated_sql: Optional[str]
    execution_status: str
    result_rows: Optional[int]
    execution_time_ms: Optional[int]
    is_favorite: bool
    created_at: datetime
    
    class Config:
        from_attributes = True

