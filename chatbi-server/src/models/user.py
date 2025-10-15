"""
User数据模型

定义用户实体及其角色枚举
"""
import enum
import uuid
from datetime import datetime
from sqlalchemy import Boolean, Column, String, Enum, DateTime, CHAR
from src.core.database import Base


class UserRole(str, enum.Enum):
    """用户角色枚举"""
    READER = "reader"  # 读者：只能查询
    ADMIN = "admin"    # 管理员：全部权限


class User(Base):
    """
    用户模型
    
    存储用户账户信息和认证凭据
    """
    __tablename__ = "users"
    
    # 主键
    id = Column(CHAR(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    
    # 用户信息
    username = Column(String(50), unique=True, nullable=False, index=True)
    email = Column(String(255), unique=True, nullable=False, index=True)
    hashed_password = Column(String(255), nullable=False)
    
    # 角色和状态
    role = Column(Enum(UserRole), nullable=False, index=True)
    is_active = Column(Boolean, default=True, nullable=False)
    
    # 时间戳
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(
        DateTime, 
        default=datetime.utcnow, 
        onupdate=datetime.utcnow, 
        nullable=False
    )
    
    def __repr__(self) -> str:
        return f"<User(id={self.id}, username={self.username}, role={self.role})>"

