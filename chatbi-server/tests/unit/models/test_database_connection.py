"""
DatabaseConnection模型单元测试

测试数据库连接模型
"""
import pytest
from sqlalchemy.orm import Session
from src.models.database_connection import DatabaseConnection, ConnectionStatus


class TestDatabaseConnectionModel:
    """数据库连接模型测试"""
    
    def test_create_database_connection(self, db: Session):
        """测试创建数据库连接"""
        conn = DatabaseConnection(
            name="测试数据库",
            description="测试用数据库连接",
            host="localhost",
            port=3306,
            database_name="test_db",
            username="test_user",
            encrypted_password="encrypted_pass",
            created_by="user-123",
            connection_status=ConnectionStatus.ACTIVE
        )
        db.add(conn)
        db.commit()
        db.refresh(conn)
        
        assert conn.id is not None
        assert conn.name == "测试数据库"
        assert conn.port == 3306
        assert conn.connection_status == ConnectionStatus.ACTIVE
    
    def test_connection_status_enum(self):
        """测试连接状态枚举"""
        assert ConnectionStatus.ACTIVE == "active"
        assert ConnectionStatus.INACTIVE == "inactive"
        assert ConnectionStatus.ERROR == "error"

