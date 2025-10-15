"""
用户管理服务

处理用户CRUD操作
"""
from typing import List, Optional
from sqlalchemy.orm import Session
from src.models.user import User, UserRole
from src.core.security import hash_password
from src.core.logging import get_logger

logger = get_logger(__name__)


class UserService:
    """用户管理服务类"""
    
    def __init__(self, db: Session):
        self.db = db
    
    async def create_user(
        self,
        username: str,
        email: str,
        password: str,
        role: str
    ) -> User:
        """
        创建新用户
        
        Args:
            username: 用户名
            email: 电子邮件
            password: 明文密码
            role: 角色（reader/admin）
            
        Returns:
            创建的用户对象
        """
        # 哈希密码
        hashed_password = hash_password(password)
        
        # 创建用户对象
        user = User(
            username=username,
            email=email,
            hashed_password=hashed_password,
            role=UserRole(role)
        )
        
        self.db.add(user)
        self.db.commit()
        self.db.refresh(user)
        
        logger.info(f"创建新用户: {username} ({role})")
        return user
    
    async def get_user_by_id(self, user_id: str) -> Optional[User]:
        """通过ID获取用户"""
        return self.db.query(User).filter(User.id == user_id).first()
    
    async def get_user_by_username(
        self, 
        username: str
    ) -> Optional[User]:
        """通过用户名获取用户"""
        return self.db.query(User).filter(
            User.username == username
        ).first()
    
    async def get_users(
        self, 
        skip: int = 0, 
        limit: int = 100
    ) -> List[User]:
        """获取用户列表"""
        return self.db.query(User).offset(skip).limit(limit).all()
    
    async def update_user(
        self, 
        user_id: str, 
        **kwargs
    ) -> Optional[User]:
        """
        更新用户信息
        
        Args:
            user_id: 用户ID
            **kwargs: 要更新的字段
            
        Returns:
            更新后的用户对象
        """
        user = await self.get_user_by_id(user_id)
        if not user:
            return None
        
        for key, value in kwargs.items():
            if hasattr(user, key) and value is not None:
                setattr(user, key, value)
        
        self.db.commit()
        self.db.refresh(user)
        
        logger.info(f"更新用户: {user.username}")
        return user

