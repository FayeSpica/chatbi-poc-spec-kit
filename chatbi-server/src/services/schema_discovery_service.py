"""
数据库模式发现服务

使用SQLAlchemy反射和Information Schema发现数据库结构
"""
from typing import Dict, Any, List
from sqlalchemy import create_engine, MetaData, inspect
from src.core.logging import get_logger

logger = get_logger(__name__)


class SchemaDiscoveryService:
    """模式发现服务"""
    
    async def discover_schema(
        self, 
        connection_url: str
    ) -> Dict[str, Any]:
        """
        发现数据库模式
        
        Args:
            connection_url: 数据库连接URL
            
        Returns:
            包含表、列、关系的模式字典
        """
        try:
            # 创建引擎
            engine = create_engine(connection_url)
            inspector = inspect(engine)
            
            # 获取所有表
            tables = []
            for table_name in inspector.get_table_names():
                columns = []
                for column in inspector.get_columns(table_name):
                    columns.append({
                        "name": column["name"],
                        "type": str(column["type"]),
                        "nullable": column["nullable"],
                        "default": str(column.get("default", ""))
                    })
                
                # 获取主键
                pk_constraint = inspector.get_pk_constraint(table_name)
                primary_keys = pk_constraint.get("constrained_columns", [])
                
                # 标记主键列
                for col in columns:
                    col["is_primary_key"] = col["name"] in primary_keys
                
                tables.append({
                    "name": table_name,
                    "columns": columns
                })
            
            # 获取外键关系
            relationships = []
            for table_name in inspector.get_table_names():
                for fk in inspector.get_foreign_keys(table_name):
                    relationships.append({
                        "from_table": table_name,
                        "from_column": fk["constrained_columns"][0],
                        "to_table": fk["referred_table"],
                        "to_column": fk["referred_columns"][0],
                        "relationship_type": "many-to-one"
                    })
            
            schema = {
                "tables": tables,
                "relationships": relationships
            }
            
            logger.info(f"发现{len(tables)}个表，{len(relationships)}个关系")
            return schema
            
        except Exception as e:
            logger.error(f"模式发现失败: {str(e)}")
            raise

