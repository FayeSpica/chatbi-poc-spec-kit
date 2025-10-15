"""
User Pydantic模式

定义用户相关的请求和响应模式
"""
from typing import Optional
from datetime import datetime
from pydantic import BaseModel, EmailStr, Field


class UserBase(BaseModel):
    """用户基础模式"""
    username: str = Field(..., min_length=3, max_length=50)
    email: EmailStr


class UserCreate(UserBase):
    """创建用户请求模式"""
    password: str = Field(..., min_length=8)
    role: str = Field(..., pattern="^(reader|admin)$")


class UserUpdate(BaseModel):
    """更新用户请求模式"""
    email: Optional[EmailStr] = None
    role: Optional[str] = Field(None, pattern="^(reader|admin)$")
    is_active: Optional[bool] = None


class UserResponse(UserBase):
    """用户响应模式"""
    id: str
    role: str
    is_active: bool
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True  # Pydantic v2


class UserInDB(UserResponse):
    """数据库中的用户模式（包含密码哈希）"""
    hashed_password: str

