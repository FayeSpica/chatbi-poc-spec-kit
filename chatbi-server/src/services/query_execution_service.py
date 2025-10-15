"""
查询执行服务

执行SQL查询并返回结果
"""
from typing import List, Dict, Any, Optional
import time
from sqlalchemy import text, create_engine
from sqlalchemy.orm import Session
from src.core.logging import get_logger
from src.utils.sql_validator import validate_sql_safety
from src.models.database_connection import DatabaseConnection
from cryptography.fernet import Fernet
from src.config import settings

logger = get_logger(__name__)


class QueryExecutionService:
    """查询执行服务"""
    
    def __init__(self, db: Session):
        self.db = db
    
    async def execute_query(
        self,
        sql: str,
        database_connection: Optional[DatabaseConnection] = None,
        max_rows: int = 10000
    ) -> Dict[str, Any]:
        """
        执行SQL查询
        
        Args:
            sql: SQL语句
            database_connection: 数据库连接对象（如果提供则使用该连接）
            max_rows: 最大返回行数
            
        Returns:
            查询结果字典（包含rows, columns, execution_time等）
        """
        # 验证SQL安全性
        validate_sql_safety(sql)
        
        # 记录开始时间
        start_time = time.time()
        
        try:
            # 如果提供了数据库连接，使用该连接
            if database_connection:
                # 解密密码
                cipher = Fernet(settings.ENCRYPTION_KEY.encode())
                decrypted_password = cipher.decrypt(
                    database_connection.encrypted_password.encode()
                ).decode()
                
                # 构建连接URL
                db_url = (
                    f"mysql+pymysql://{database_connection.username}:"
                    f"{decrypted_password}@{database_connection.host}:"
                    f"{database_connection.port}/{database_connection.database_name}"
                )
                
                # 创建临时引擎
                engine = create_engine(db_url)
                connection = engine.connect()
                
                logger.info(f"使用数据库: {database_connection.database_name}")
                
                # 执行查询
                result = connection.execute(text(sql))
            else:
                # 使用默认连接
                result = self.db.execute(text(sql))
            
            # 获取结果
            rows = result.fetchmany(max_rows)
            columns = result.keys()
            
            # 转换为字典列表，处理特殊类型
            from decimal import Decimal
            from datetime import date, datetime
            
            def convert_value(value):
                """转换特殊类型为JSON可序列化的值"""
                if isinstance(value, Decimal):
                    return float(value)
                elif isinstance(value, (date, datetime)):
                    return value.isoformat()
                elif value is None:
                    return None
                else:
                    return value
            
            results = [
                {col: convert_value(val) for col, val in zip(columns, row)}
                for row in rows
            ]
            
            # 清理连接
            if database_connection:
                connection.close()
                engine.dispose()
            
            # 计算执行时间
            execution_time_ms = int((time.time() - start_time) * 1000)
            
            logger.info(
                f"查询执行成功: {len(results)}行, {execution_time_ms}ms"
            )
            
            return {
                "results": results,
                "result_count": len(results),
                "execution_time_ms": execution_time_ms,
                "columns": list(columns)
            }
            
        except Exception as e:
            execution_time_ms = int((time.time() - start_time) * 1000)
            logger.error(f"查询执行失败: {str(e)}")
            raise

