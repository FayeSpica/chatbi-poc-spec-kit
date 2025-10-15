"""
DatabaseService单元测试

测试数据库连接管理服务
"""
import pytest
from src.services.database_service import DatabaseService


class TestDatabaseService:
    """数据库服务测试"""
    
    @pytest.mark.asyncio
    async def test_create_connection(self, db):
        """测试创建数据库连接"""
        service = DatabaseService(db)
        
        connection = await service.create_connection(
            name="测试DB",
            host="localhost",
            port=3306,
            database_name="test_db",
            username="user",
            password="password",
            created_by="user-123"
        )
        
        assert connection.name == "测试DB"
        assert connection.encrypted_password != "password"  # 应该被加密
    
    @pytest.mark.asyncio
    async def test_test_connection(self, db):
        """测试连接测试功能"""
        # 将在实施后完善
        pass

