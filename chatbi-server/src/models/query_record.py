"""
QueryRecord数据模型

定义查询记录实体，存储单次查询的完整信息
"""
import enum
import uuid
from datetime import datetime
from sqlalchemy import Column, String, Text, Enum, DateTime, Integer, Boolean, ForeignKey, JSON, CHAR
from src.core.database import Base


class ExecutionStatus(str, enum.Enum):
    """查询执行状态枚举"""
    PENDING = "pending"    # 等待中
    SUCCESS = "success"    # 成功
    FAILED = "failed"      # 失败
    TIMEOUT = "timeout"    # 超时


class QueryRecord(Base):
    """
    查询记录模型
    
    存储单次查询的完整信息
    """
    __tablename__ = "query_records"
    
    # 主键
    id = Column(CHAR(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    
    # 关联（可选会话）
    session_id = Column(
        CHAR(36), 
        ForeignKey("query_sessions.id"), 
        nullable=True, 
        index=True
    )
    user_id = Column(CHAR(36), ForeignKey("users.id"), nullable=False, index=True)
    database_connection_id = Column(CHAR(36), nullable=False, index=True)
    
    # 查询内容
    user_question = Column(Text, nullable=False)  # 用户的自然语言问题
    semantic_query = Column(JSON, nullable=True)  # 语义查询DSL
    generated_sql = Column(Text, nullable=True)   # 生成的SQL
    
    # 执行结果
    execution_status = Column(Enum(ExecutionStatus), default=ExecutionStatus.PENDING)
    result_rows = Column(Integer, nullable=True)
    result_preview = Column(JSON, nullable=True)  # 前100行结果
    error_message = Column(Text, nullable=True)
    execution_time_ms = Column(Integer, nullable=True)
    
    # 用户标记
    is_favorite = Column(Boolean, default=False, nullable=False)
    
    # 时间戳
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False, index=True)
    
    def __repr__(self) -> str:
        return f"<QueryRecord(id={self.id}, question={self.user_question[:30]}...)>"

