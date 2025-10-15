"""
查询API端点

提供自然语言查询执行和会话管理端点
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from src.core.database import get_db
from src.api.deps import get_current_user
from src.schemas.query import (
    QueryExecuteRequest,
    QueryExecuteResponse,
    SessionCreateRequest,
    SessionResponse
)
from src.models.user import User
from src.models.query_session import QuerySession, SessionStatus
from src.models.query_record import QueryRecord, ExecutionStatus
from src.models.database_connection import DatabaseConnection
from src.services.nl_to_semantic_service import NLToSemanticService
from src.services.semantic_to_sql_service import SemanticToSQLService
from src.services.query_execution_service import QueryExecutionService
from src.services.database_service import DatabaseService
from src.core.ollama_client import ollama_client
from src.core.logging import get_logger
import time
import json

logger = get_logger(__name__)

router = APIRouter(prefix="/query", tags=["query"])


@router.post("/execute", response_model=QueryExecuteResponse)
async def execute_query(
    request: QueryExecuteRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    执行自然语言查询
    
    将自然语言问题转换为SQL并执行
    """
    start_time = time.time()
    
    try:
        # 获取数据库连接信息
        db_connection = db.query(DatabaseConnection).filter(
            DatabaseConnection.id == request.database_id
        ).first()
        
        if not db_connection:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="数据库连接不存在"
            )
        
        # 获取数据库schema
        db_service = DatabaseService(db)
        schema_info = await db_service.get_schema(request.database_id)
        
        # 构建schema_context供Ollama使用
        schema_context = {
            "database_name": db_connection.database_name,
            "tables": []
        }
        
        for table in schema_info["tables"]:
            table_info = {
                "name": table["name"],
                "columns": [
                    {
                        "name": col["name"],
                        "type": col["type"],
                        "nullable": col.get("nullable", True)
                    }
                    for col in table["columns"]
                ]
            }
            schema_context["tables"].append(table_info)
        
        logger.info(f"Schema context: {len(schema_context['tables'])} 表")
        
        # 步骤1: 自然语言 → 语义查询
        nl_service = NLToSemanticService(ollama_client)
        semantic_query = await nl_service.convert(
            question=request.question,
            schema_context=schema_context
        )
        
        # 步骤2: 语义查询 → SQL
        sql_service = SemanticToSQLService()
        generated_sql = sql_service.convert(
            semantic_query=semantic_query,
            database_name=db_connection.database_name
        )
        
        # 步骤3: 执行SQL（使用用户选择的数据库）
        exec_service = QueryExecutionService(db)
        result = await exec_service.execute_query(
            sql=generated_sql,
            database_connection=db_connection
        )
        
        # 步骤4: 保存查询记录
        query_record = QueryRecord(
            session_id=request.session_id,
            user_id=current_user.id,
            database_connection_id=request.database_id,
            user_question=request.question,
            semantic_query=semantic_query,
            generated_sql=generated_sql,
            execution_status=ExecutionStatus.SUCCESS,
            result_rows=result["result_count"],
            result_preview=result["results"][:100],
            execution_time_ms=result["execution_time_ms"]
        )
        db.add(query_record)
        db.commit()
        db.refresh(query_record)
        
        return QueryExecuteResponse(
            query_id=query_record.id,
            semantic_query=semantic_query,
            generated_sql=generated_sql,
            results=result["results"],
            result_count=result["result_count"],
            execution_time_ms=result["execution_time_ms"],
            explanation=f"已执行查询并返回{result['result_count']}条结果"
        )
        
    except Exception as e:
        # 保存失败的查询记录
        execution_time_ms = int((time.time() - start_time) * 1000)
        query_record = QueryRecord(
            user_id=current_user.id,
            database_connection_id=request.database_id,
            user_question=request.question,
            execution_status=ExecutionStatus.FAILED,
            error_message=str(e),
            execution_time_ms=execution_time_ms
        )
        db.add(query_record)
        db.commit()
        
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"查询执行失败: {str(e)}"
        )


@router.post("/sessions", response_model=SessionResponse, status_code=status.HTTP_201_CREATED)
async def create_session(
    request: SessionCreateRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """创建查询会话（用于多轮对话）"""
    session = QuerySession(
        user_id=current_user.id,
        database_connection_id=request.database_id,
        session_name=request.session_name
    )
    db.add(session)
    db.commit()
    db.refresh(session)
    
    return session


@router.get("/sessions/{session_id}", response_model=SessionResponse)
async def get_session(
    session_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """获取会话详情"""
    session = db.query(QuerySession).filter(
        QuerySession.id == session_id,
        QuerySession.user_id == current_user.id
    ).first()
    
    if not session:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="会话不存在"
        )
    
    return session

