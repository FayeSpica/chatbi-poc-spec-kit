"""查询历史API端点"""
from typing import List
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from src.core.database import get_db
from src.api.deps import get_current_user
from src.schemas.query import QueryRecordResponse
from src.services.query_history_service import QueryHistoryService
from src.models.user import User

router = APIRouter(prefix="/history", tags=["history"])


@router.get("/", response_model=List[QueryRecordResponse])
async def get_history(
    page: int = 1,
    page_size: int = 20,
    favorites_only: bool = False,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """获取查询历史"""
    service = QueryHistoryService(db)
    skip = (page - 1) * page_size
    history = await service.get_user_history(
        user_id=str(current_user.id),
        skip=skip,
        limit=page_size,
        favorites_only=favorites_only
    )
    return history


@router.post("/{record_id}/favorite", response_model=QueryRecordResponse)
async def toggle_favorite(
    record_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """切换收藏状态"""
    service = QueryHistoryService(db)
    record = await service.toggle_favorite(record_id, str(current_user.id))
    return record

