"""
语义模型管理服务
"""
from typing import List
from sqlalchemy.orm import Session
from src.models.semantic_entity import SemanticEntity
from src.core.logging import get_logger

logger = get_logger(__name__)


class SemanticService:
    """语义模型管理服务"""
    
    def __init__(self, db: Session):
        self.db = db
    
    async def create_entity(
        self,
        database_connection_id: str,
        name: str,
        display_name: str,
        source_table: str,
        created_by: str,
        **kwargs
    ) -> SemanticEntity:
        """创建语义实体"""
        entity = SemanticEntity(
            database_connection_id=database_connection_id,
            name=name,
            display_name=display_name,
            source_table=source_table,
            created_by=created_by,
            **kwargs
        )
        
        self.db.add(entity)
        self.db.commit()
        self.db.refresh(entity)
        
        logger.info(f"创建语义实体: {name}")
        return entity
    
    async def get_entities(
        self, 
        database_id: str
    ) -> List[SemanticEntity]:
        """获取数据库的所有语义实体"""
        return self.db.query(SemanticEntity).filter(
            SemanticEntity.database_connection_id == database_id
        ).all()

