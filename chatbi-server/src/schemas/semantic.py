"""Semantic Pydantic模式"""
from typing import Optional, List
from datetime import datetime
from pydantic import BaseModel


class SemanticEntityCreate(BaseModel):
    database_connection_id: str
    name: str
    display_name: str
    description: Optional[str] = None
    source_table: str
    synonyms: Optional[List[str]] = None


class SemanticEntityResponse(BaseModel):
    id: str
    name: str
    display_name: str
    description: Optional[str]
    source_table: str
    is_active: bool
    created_at: datetime
    
    class Config:
        from_attributes = True

