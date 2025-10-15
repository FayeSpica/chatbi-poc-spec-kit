"""
数据库连接管理服务

处理数据库连接的创建、测试和管理
"""
from typing import List, Optional, Dict, Any
from sqlalchemy.orm import Session
from sqlalchemy import create_engine, text
from cryptography.fernet import Fernet
from src.models.database_connection import DatabaseConnection, ConnectionStatus
from src.config import settings
from src.core.logging import get_logger

logger = get_logger(__name__)


class DatabaseService:
    """数据库连接管理服务"""
    
    def __init__(self, db: Session):
        self.db = db
        # 使用配置的加密密钥
        self.cipher = Fernet(settings.ENCRYPTION_KEY.encode()[:44])
    
    async def create_connection(
        self,
        name: str,
        host: str,
        port: int,
        database_name: str,
        username: str,
        password: str,
        created_by: str,
        description: str = None
    ) -> DatabaseConnection:
        """
        创建新的数据库连接
        
        Args:
            name: 连接名称
            host: 数据库主机
            port: 端口
            database_name: 数据库名
            username: 用户名
            password: 密码（明文，将被加密）
            created_by: 创建者用户ID
            description: 描述
            
        Returns:
            创建的数据库连接对象
        """
        # 加密密码
        encrypted_password = self._encrypt_password(password)
        
        # 创建连接对象
        connection = DatabaseConnection(
            name=name,
            description=description,
            host=host,
            port=port,
            database_name=database_name,
            username=username,
            encrypted_password=encrypted_password,
            created_by=created_by,
            connection_status=ConnectionStatus.INACTIVE
        )
        
        self.db.add(connection)
        self.db.commit()
        self.db.refresh(connection)
        
        logger.info(f"创建数据库连接: {name}")
        return connection
    
    async def test_connection(
        self, 
        connection_id: str
    ) -> bool:
        """
        测试数据库连接
        
        Args:
            connection_id: 连接ID
            
        Returns:
            连接是否成功
        """
        connection = await self.get_connection(connection_id)
        if not connection:
            return False
        
        try:
            # 解密密码
            password = self._decrypt_password(connection.encrypted_password)
            
            # 构建连接URL
            url = self._build_connection_url(
                connection.host,
                connection.port,
                connection.database_name,
                connection.username,
                password
            )
            
            # 尝试连接
            engine = create_engine(url)
            conn = engine.connect()
            conn.close()
            
            # 更新连接状态
            connection.connection_status = ConnectionStatus.ACTIVE
            self.db.commit()
            
            logger.info(f"数据库连接测试成功: {connection.name}")
            return True
            
        except Exception as e:
            connection.connection_status = ConnectionStatus.ERROR
            self.db.commit()
            logger.error(f"数据库连接测试失败: {str(e)}")
            return False
    
    async def get_connection(
        self, 
        connection_id: str
    ) -> Optional[DatabaseConnection]:
        """获取数据库连接"""
        return self.db.query(DatabaseConnection).filter(
            DatabaseConnection.id == connection_id
        ).first()
    
    async def get_connections(
        self, 
        skip: int = 0, 
        limit: int = 100
    ) -> List[DatabaseConnection]:
        """获取所有数据库连接"""
        return self.db.query(DatabaseConnection).offset(skip).limit(limit).all()
    
    async def get_schema(
        self, 
        connection_id: str
    ) -> Dict[str, Any]:
        """
        获取数据库模式信息
        
        Args:
            connection_id: 数据库连接ID
            
        Returns:
            数据库模式信息（表、列、关系等）
        """
        connection = await self.get_connection(connection_id)
        if not connection:
            raise ValueError(f"数据库连接不存在: {connection_id}")
        
        try:
            # 解密密码
            password = self._decrypt_password(connection.encrypted_password)
            
            # 构建连接URL
            url = self._build_connection_url(
                connection.host,
                connection.port,
                connection.database_name,
                connection.username,
                password
            )
            
            # 连接数据库
            engine = create_engine(url)
            conn = engine.connect()
            
            # 获取所有表
            tables_result = conn.execute(text("""
                SELECT TABLE_NAME 
                FROM information_schema.TABLES 
                WHERE TABLE_SCHEMA = :db_name 
                ORDER BY TABLE_NAME
            """), {"db_name": connection.database_name})
            
            tables_info = []
            for table_row in tables_result:
                table_name = table_row[0]
                
                # 获取表的列信息
                columns_result = conn.execute(text("""
                    SELECT 
                        COLUMN_NAME,
                        DATA_TYPE,
                        IS_NULLABLE,
                        COLUMN_KEY
                    FROM information_schema.COLUMNS
                    WHERE TABLE_SCHEMA = :db_name 
                      AND TABLE_NAME = :table_name
                    ORDER BY ORDINAL_POSITION
                """), {"db_name": connection.database_name, "table_name": table_name})
                
                columns = []
                for col_row in columns_result:
                    columns.append({
                        "name": col_row[0],
                        "type": col_row[1],
                        "nullable": col_row[2] == "YES",
                        "is_primary_key": col_row[3] == "PRI"
                    })
                
                tables_info.append({
                    "name": table_name,
                    "columns": columns
                })
            
            conn.close()
            engine.dispose()
            
            logger.info(f"获取数据库模式成功: {len(tables_info)} 个表")
            
            return {
                "tables": tables_info,
                "relationships": []  # TODO: 通过外键推断关系
            }
            
        except Exception as e:
            logger.error(f"获取数据库模式失败: {str(e)}")
            raise
    
    def _encrypt_password(self, password: str) -> str:
        """加密密码（AES-256）"""
        return self.cipher.encrypt(password.encode()).decode()
    
    def _decrypt_password(self, encrypted: str) -> str:
        """解密密码"""
        return self.cipher.decrypt(encrypted.encode()).decode()
    
    def _build_connection_url(
        self, 
        host: str, 
        port: int, 
        database: str,
        username: str, 
        password: str
    ) -> str:
        """构建SQLAlchemy连接URL"""
        return f"mysql+pymysql://{username}:{password}@{host}:{port}/{database}"

