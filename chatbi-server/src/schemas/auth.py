"""
Auth Pydantic模式

定义认证相关的请求和响应模式
"""
from pydantic import BaseModel, Field


class LoginRequest(BaseModel):
    """登录请求模式"""
    username: str = Field(..., min_length=3)
    password: str = Field(..., min_length=8)


class TokenResponse(BaseModel):
    """令牌响应模式"""
    access_token: str
    refresh_token: str
    token_type: str = "bearer"
    expires_in: int  # 秒


class RefreshTokenRequest(BaseModel):
    """刷新令牌请求模式"""
    refresh_token: str


class TokenPayload(BaseModel):
    """令牌payload模式"""
    sub: str  # user_id
    role: str
    exp: int

