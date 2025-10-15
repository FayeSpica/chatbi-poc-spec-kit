"""
QuerySession数据模型

定义查询会话实体，用于维护对话上下文
"""
import enum
import uuid
from datetime import datetime, timedelta
from sqlalchemy import Column, String, Enum, DateTime, ForeignKey, JSON, CHAR
from src.core.database import Base
from src.config import settings


class SessionStatus(str, enum.Enum):
    """会话状态枚举"""
    ACTIVE = "active"      # 活跃
    CLOSED = "closed"      # 已关闭
    EXPIRED = "expired"    # 已过期


class QuerySession(Base):
    """
    查询会话模型
    
    存储用户的对话会话，维护多轮查询上下文
    """
    __tablename__ = "query_sessions"
    
    # 主键
    id = Column(CHAR(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    
    # 关联
    user_id = Column(CHAR(36), ForeignKey("users.id"), nullable=False, index=True)
    database_connection_id = Column(
        CHAR(36), 
        nullable=False, 
        index=True
    )
    
    # 会话信息
    session_name = Column(String(200), nullable=True)
    context_data = Column(JSON, nullable=True)  # 前文查询引用
    status = Column(Enum(SessionStatus), default=SessionStatus.ACTIVE, nullable=False)
    
    # 时间戳
    started_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    last_activity_at = Column(
        DateTime, 
        default=datetime.utcnow, 
        onupdate=datetime.utcnow, 
        nullable=False
    )
    expires_at = Column(DateTime, nullable=False)
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        # 设置默认过期时间（2小时）
        if not self.expires_at:
            self.expires_at = datetime.utcnow() + timedelta(
                hours=settings.SESSION_EXPIRE_HOURS
            )
    
    def __repr__(self) -> str:
        return f"<QuerySession(id={self.id}, user_id={self.user_id}, status={self.status})>"

