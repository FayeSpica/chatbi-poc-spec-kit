"""语义模型API端点"""
from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from src.core.database import get_db
from src.api.deps import require_admin
from src.schemas.semantic import SemanticEntityCreate, SemanticEntityResponse
from src.services.semantic_service import SemanticService
from src.models.user import User

router = APIRouter(prefix="/semantic", tags=["semantic"])


@router.get("/entities", response_model=List[SemanticEntityResponse])
async def list_entities(
    database_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_admin)
):
    """列出语义实体"""
    service = SemanticService(db)
    entities = await service.get_entities(database_id)
    return entities


@router.post("/entities", response_model=SemanticEntityResponse, status_code=status.HTTP_201_CREATED)
async def create_entity(
    entity_data: SemanticEntityCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_admin)
):
    """创建语义实体"""
    service = SemanticService(db)
    entity = await service.create_entity(
        database_connection_id=str(entity_data.database_connection_id),
        name=entity_data.name,
        display_name=entity_data.display_name,
        source_table=entity_data.source_table,
        created_by=str(current_user.id),
        description=entity_data.description,
        synonyms=entity_data.synonyms
    )
    return entity

