"""
认证服务

处理用户认证、令牌生成等业务逻辑
"""
from datetime import timedelta
from typing import Optional
from sqlalchemy.orm import Session
from src.models.user import User
from src.core.security import (
    verify_password, 
    create_access_token, 
    hash_password
)
from src.config import settings
from src.core.logging import get_logger

logger = get_logger(__name__)


class AuthService:
    """认证服务类"""
    
    def __init__(self, db: Session):
        self.db = db
    
    async def authenticate_user(
        self, 
        username: str, 
        password: str
    ) -> Optional[User]:
        """
        验证用户凭据
        
        Args:
            username: 用户名
            password: 密码
            
        Returns:
            用户对象（如果认证成功），否则None
        """
        user = self.db.query(User).filter(
            User.username == username
        ).first()
        
        if not user:
            logger.warning(f"用户名不存在: {username}")
            return None
        
        if not user.is_active:
            logger.warning(f"用户已停用: {username}")
            return None
        
        if not self.verify_password(password, user.hashed_password):
            logger.warning(f"密码错误: {username}")
            return None
        
        logger.info(f"用户认证成功: {username}")
        return user
    
    def verify_password(
        self, 
        plain_password: str, 
        hashed_password: str
    ) -> bool:
        """验证密码（委托给core.security）"""
        return verify_password(plain_password, hashed_password)
    
    def create_access_token(
        self, 
        user_id: str, 
        role: str
    ) -> str:
        """
        创建访问令牌
        
        Args:
            user_id: 用户ID
            role: 用户角色
            
        Returns:
            JWT令牌字符串
        """
        data = {"sub": str(user_id), "role": role}
        token = create_access_token(data)
        return token
    
    def create_refresh_token(
        self, 
        user_id: str
    ) -> str:
        """
        创建刷新令牌
        
        Args:
            user_id: 用户ID
            
        Returns:
            刷新令牌字符串
        """
        data = {"sub": str(user_id), "type": "refresh"}
        expires_delta = timedelta(
            days=settings.JWT_REFRESH_TOKEN_EXPIRE_DAYS
        )
        token = create_access_token(data, expires_delta)
        return token

