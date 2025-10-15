"""
UserService单元测试

测试用户管理服务
"""
import pytest
from src.services.user_service import UserService


class TestUserService:
    """用户服务测试类"""
    
    @pytest.mark.asyncio
    async def test_create_user(self, db):
        """测试创建用户"""
        service = UserService(db)
        
        user = await service.create_user(
            username="newuser",
            email="new@example.com",
            password="password123",
            role="reader"
        )
        
        assert user.username == "newuser"
        assert user.email == "new@example.com"
        assert user.role == "reader"
    
    @pytest.mark.asyncio
    async def test_get_user_by_username(self, db):
        """测试通过用户名获取用户"""
        pass

