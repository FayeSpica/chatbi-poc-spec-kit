"""查询历史服务"""
from typing import List
from sqlalchemy.orm import Session
from src.models.query_record import QueryRecord
from src.core.logging import get_logger

logger = get_logger(__name__)


class QueryHistoryService:
    """查询历史管理服务"""
    
    def __init__(self, db: Session):
        self.db = db
    
    async def get_user_history(
        self,
        user_id: str,
        skip: int = 0,
        limit: int = 20,
        favorites_only: bool = False
    ) -> List[QueryRecord]:
        """获取用户查询历史"""
        query = self.db.query(QueryRecord).filter(
            QueryRecord.user_id == user_id
        )
        
        if favorites_only:
            query = query.filter(QueryRecord.is_favorite == True)
        
        return query.order_by(
            QueryRecord.created_at.desc()
        ).offset(skip).limit(limit).all()
    
    async def toggle_favorite(
        self,
        record_id: str,
        user_id: str
    ) -> QueryRecord:
        """切换收藏状态"""
        record = self.db.query(QueryRecord).filter(
            QueryRecord.id == record_id,
            QueryRecord.user_id == user_id
        ).first()
        
        if record:
            record.is_favorite = not record.is_favorite
            self.db.commit()
            self.db.refresh(record)
        
        return record

