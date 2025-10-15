"""
QuerySession模型单元测试

测试查询会话模型
"""
import pytest
from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from src.models.query_session import QuerySession, SessionStatus


class TestQuerySessionModel:
    """查询会话模型测试"""
    
    def test_create_query_session(self, db: Session):
        """测试创建查询会话"""
        session = QuerySession(
            user_id="user-123",
            database_connection_id="db-456",
            status=SessionStatus.ACTIVE
        )
        db.add(session)
        db.commit()
        db.refresh(session)
        
        assert session.id is not None
        assert session.user_id == "user-123"
        assert session.status == SessionStatus.ACTIVE
        assert session.expires_at is not None
    
    def test_session_expiry_default(self, db: Session):
        """测试会话默认2小时过期"""
        session = QuerySession(
            user_id="user-123",
            database_connection_id="db-456"
        )
        db.add(session)
        db.commit()
        db.refresh(session)
        
        # 过期时间应该约为开始时间+2小时
        expected_expire = session.started_at + timedelta(hours=2)
        assert abs((session.expires_at - expected_expire).total_seconds()) < 60

