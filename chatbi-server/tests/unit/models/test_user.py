"""
User模型单元测试

测试用户模型的创建、验证和业务规则
"""
import pytest
from sqlalchemy.orm import Session
from src.models.user import User, UserRole


class TestUserModel:
    """用户模型测试类"""
    
    def test_create_user(self, db: Session):
        """测试创建用户"""
        user = User(
            username="testuser",
            email="test@example.com",
            hashed_password="hashedpassword123",
            role=UserRole.READER
        )
        db.add(user)
        db.commit()
        db.refresh(user)
        
        assert user.id is not None
        assert user.username == "testuser"
        assert user.email == "test@example.com"
        assert user.role == UserRole.READER
        assert user.is_active is True
    
    def test_user_role_enum(self):
        """测试用户角色枚举"""
        assert UserRole.READER == "reader"
        assert UserRole.ADMIN == "admin"
    
    def test_username_uniqueness(self, db: Session):
        """测试用户名唯一性约束"""
        user1 = User(
            username="testuser",
            email="test1@example.com",
            hashed_password="hash1",
            role=UserRole.READER
        )
        user2 = User(
            username="testuser",  # 重复的用户名
            email="test2@example.com",
            hashed_password="hash2",
            role=UserRole.READER
        )
        
        db.add(user1)
        db.commit()
        
        db.add(user2)
        with pytest.raises(Exception):  # 应该抛出唯一性约束错误
            db.commit()

