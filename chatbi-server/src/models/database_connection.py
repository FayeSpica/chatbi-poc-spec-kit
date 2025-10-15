"""
DatabaseConnection数据模型

定义MySQL数据库连接配置实体
"""
import enum
import uuid
from datetime import datetime
from sqlalchemy import Column, String, Integer, Text, Enum, DateTime, ForeignKey, JSON, CHAR
from src.core.database import Base


class ConnectionStatus(str, enum.Enum):
    """连接状态枚举"""
    ACTIVE = "active"      # 活跃
    INACTIVE = "inactive"  # 非活跃
    ERROR = "error"        # 错误


class DatabaseConnection(Base):
    """
    数据库连接模型
    
    存储MySQL数据库连接配置和元数据
    """
    __tablename__ = "database_connections"
    
    # 主键
    id = Column(CHAR(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    
    # 连接信息
    name = Column(String(100), unique=True, nullable=False, index=True)
    description = Column(Text, nullable=True)
    host = Column(String(255), nullable=False)
    port = Column(Integer, nullable=False, default=3306)
    database_name = Column(String(100), nullable=False)
    username = Column(String(100), nullable=False)
    encrypted_password = Column(String(500), nullable=False)
    
    # 元数据缓存
    schema_metadata = Column(JSON, nullable=True)  # 表、列、关系信息
    last_schema_sync = Column(DateTime, nullable=True)
    
    # 状态
    connection_status = Column(
        Enum(ConnectionStatus), 
        default=ConnectionStatus.INACTIVE, 
        nullable=False,
        index=True
    )
    
    # 创建者
    created_by = Column(CHAR(36), ForeignKey("users.id"), nullable=False)
    
    # 时间戳
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(
        DateTime, 
        default=datetime.utcnow, 
        onupdate=datetime.utcnow, 
        nullable=False
    )
    
    def __repr__(self) -> str:
        return f"<DatabaseConnection(id={self.id}, name={self.name}, status={self.connection_status})>"

