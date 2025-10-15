#!/usr/bin/env python3
"""
初始化默认数据库连接

自动创建指向Docker MySQL的默认数据库连接
"""
import sys
import os
import asyncio

# 添加项目路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from sqlalchemy.orm import Session
from src.core.database import SessionLocal
from src.models.user import User
from src.models.database_connection import DatabaseConnection
from src.services.database_service import DatabaseService
from src.core.logging import get_logger

logger = get_logger(__name__)


async def init_default_database():
    """初始化默认数据库连接"""
    db: Session = SessionLocal()
    
    try:
        # 获取admin用户
        admin_user = db.query(User).filter(User.username == "admin").first()
        if not admin_user:
            logger.error("Admin用户不存在，请先创建admin用户")
            return False
        
        # 检查是否已存在默认连接
        existing = db.query(DatabaseConnection).filter(
            DatabaseConnection.name == "Docker MySQL (默认)"
        ).first()
        
        if existing:
            logger.info("默认数据库连接已存在，删除旧连接...")
            db.delete(existing)
            db.commit()
        
        # 创建数据库服务
        db_service = DatabaseService(db)
        
        # 创建默认数据库连接（连接到Docker MySQL）
        logger.info("创建默认数据库连接...")
        connection = await db_service.create_connection(
            name="Docker MySQL (默认)",
            description="Docker Compose启动的MySQL数据库 - 用于测试和演示",
            host="localhost",  # 本地访问Docker MySQL
            port=3306,
            database_name="chatbi",
            username="chatbi",
            password="chatbipassword",  # 将被加密存储
            created_by=str(admin_user.id)
        )
        
        logger.info(f"✅ 默认数据库连接创建成功！")
        logger.info(f"   名称: {connection.name}")
        logger.info(f"   主机: {connection.host}:{connection.port}")
        logger.info(f"   数据库: {connection.database_name}")
        logger.info(f"   ID: {connection.id}")
        
        # 测试连接
        logger.info("测试数据库连接...")
        is_connected = await db_service.test_connection(connection.id)
        
        if is_connected:
            logger.info("✅ 数据库连接测试成功！")
            return True
        else:
            logger.warning("⚠️  数据库连接测试失败，请检查Docker MySQL是否运行")
            return False
            
    except Exception as e:
        logger.error(f"❌ 初始化失败: {e}")
        import traceback
        traceback.print_exc()
        db.rollback()
        return False
    finally:
        db.close()


if __name__ == "__main__":
    print("=" * 60)
    print("ChatBI - 初始化默认数据库连接")
    print("=" * 60)
    print()
    
    success = asyncio.run(init_default_database())
    
    print()
    print("=" * 60)
    if success:
        print("✅ 初始化完成！")
        print()
        print("现在您可以直接在界面上使用默认数据库连接进行查询。")
        print()
        print("数据库连接信息:")
        print("  名称: Docker MySQL (默认)")
        print("  主机: localhost:3306")
        print("  数据库: chatbi")
    else:
        print("❌ 初始化失败！")
        print()
        print("请确保:")
        print("  1. Docker MySQL正在运行 (docker-compose up -d mysql)")
        print("  2. Admin用户已创建")
    print("=" * 60)
    
    sys.exit(0 if success else 1)

