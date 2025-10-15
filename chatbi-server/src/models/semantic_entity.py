"""
SemanticEntity数据模型

定义语义实体，映射业务概念到数据库表
"""
import uuid
from datetime import datetime
from sqlalchemy import Column, String, Text, Boolean, DateTime, ForeignKey, JSON, CHAR
from src.core.database import Base


class SemanticEntity(Base):
    """语义实体模型"""
    __tablename__ = "semantic_entities"
    
    id = Column(CHAR(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    database_connection_id = Column(CHAR(36), nullable=False, index=True)
    name = Column(String(100), nullable=False)
    display_name = Column(String(100), nullable=False)
    description = Column(Text, nullable=True)
    source_table = Column(String(100), nullable=False)
    synonyms = Column(JSON, nullable=True)
    is_active = Column(Boolean, default=True, nullable=False)
    created_by = Column(CHAR(36), ForeignKey("users.id"), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self) -> str:
        return f"<SemanticEntity(id={self.id}, name={self.name})>"

