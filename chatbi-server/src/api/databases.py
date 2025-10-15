"""
数据库连接API端点

提供数据库连接管理端点（仅管理员）
"""
from typing import List
from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from src.core.database import get_db
from src.api.deps import require_admin
from src.schemas.database import (
    DatabaseConnectionCreate,
    DatabaseConnectionResponse,
    DatabaseSchema,
    ConnectionTestResponse
)
from src.services.database_service import DatabaseService
from src.services.schema_discovery_service import SchemaDiscoveryService
from src.models.user import User
from src.models.database_connection import ConnectionStatus

router = APIRouter(prefix="/databases", tags=["databases"])


@router.get("/", response_model=List[DatabaseConnectionResponse])
async def list_databases(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_admin)
):
    """列出所有数据库连接（管理员）"""
    service = DatabaseService(db)
    connections = await service.get_connections(skip=skip, limit=limit)
    return connections


@router.post("/", response_model=DatabaseConnectionResponse, status_code=status.HTTP_201_CREATED)
async def create_database(
    connection_data: DatabaseConnectionCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_admin)
):
    """创建数据库连接（管理员）"""
    service = DatabaseService(db)
    
    # 创建连接
    connection = await service.create_connection(
        name=connection_data.name,
        host=connection_data.host,
        port=connection_data.port,
        database_name=connection_data.database_name,
        username=connection_data.username,
        password=connection_data.password,
        created_by=str(current_user.id),
        description=connection_data.description
    )
    
    # 测试连接
    test_result = await service.test_connection(str(connection.id))
    if not test_result:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="数据库连接测试失败，请检查连接参数"
        )
    
    return connection


@router.get("/{database_id}", response_model=DatabaseConnectionResponse)
async def get_database(
    database_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_admin)
):
    """获取数据库连接详情"""
    service = DatabaseService(db)
    connection = await service.get_connection(database_id)
    
    if not connection:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="数据库连接不存在"
        )
    
    return connection


@router.post("/{database_id}/test", response_model=ConnectionTestResponse)
async def test_database(
    database_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_admin)
):
    """测试数据库连接"""
    service = DatabaseService(db)
    
    result = await service.test_connection(database_id)
    
    if result:
        return ConnectionTestResponse(
            status="connected",
            message="连接成功"
        )
    else:
        return ConnectionTestResponse(
            status="failed",
            message="连接失败，请检查配置"
        )


@router.get("/{database_id}/schema", response_model=DatabaseSchema)
async def get_database_schema(
    database_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_admin)
):
    """获取数据库模式"""
    db_service = DatabaseService(db)
    connection = await db_service.get_connection(database_id)
    
    if not connection:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="数据库连接不存在"
        )
    
    # 检查是否有缓存的模式
    if connection.schema_metadata:
        return DatabaseSchema(**connection.schema_metadata)
    
    # 发现模式
    schema_service = SchemaDiscoveryService()
    password = db_service._decrypt_password(connection.encrypted_password)
    url = db_service._build_connection_url(
        connection.host,
        connection.port,
        connection.database_name,
        connection.username,
        password
    )
    
    schema = await schema_service.discover_schema(url)
    
    # 缓存模式
    connection.schema_metadata = schema
    connection.last_schema_sync = datetime.utcnow()
    db.commit()
    
    return DatabaseSchema(**schema)

