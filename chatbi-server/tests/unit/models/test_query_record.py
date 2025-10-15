"""
QueryRecord模型单元测试

测试查询记录模型
"""
import pytest
from sqlalchemy.orm import Session
from src.models.query_record import QueryRecord, ExecutionStatus


class TestQueryRecordModel:
    """查询记录模型测试"""
    
    def test_create_query_record(self, db: Session):
        """测试创建查询记录"""
        record = QueryRecord(
            user_id="user-123",
            database_connection_id="db-456",
            user_question="显示总销售额",
            execution_status=ExecutionStatus.SUCCESS
        )
        db.add(record)
        db.commit()
        db.refresh(record)
        
        assert record.id is not None
        assert record.user_question == "显示总销售额"
        assert record.execution_status == ExecutionStatus.SUCCESS
        assert record.is_favorite is False

