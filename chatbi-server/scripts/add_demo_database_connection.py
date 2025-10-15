#!/usr/bin/env python3
"""
添加示例数据库连接

将chatbi_demo数据库添加到系统的数据库连接列表
"""
import sys
import os
import asyncio

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from sqlalchemy.orm import Session
from src.core.database import SessionLocal
from src.models.user import User
from src.models.database_connection import DatabaseConnection
from src.services.database_service import DatabaseService
from src.core.logging import get_logger

logger = get_logger(__name__)


async def add_demo_connection():
    """添加示例数据库连接"""
    db: Session = SessionLocal()
    
    try:
        # 获取admin用户
        admin_user = db.query(User).filter(User.username == "admin").first()
        if not admin_user:
            print("❌ Admin用户不存在，请先创建admin用户")
            return False
        
        # 删除旧的默认连接和demo连接
        old_connections = db.query(DatabaseConnection).filter(
            DatabaseConnection.name.in_([
                "Docker MySQL (默认)",
                "示例数据库 - chatbi_demo"
            ])
        ).all()
        
        if old_connections:
            print(f"清理旧连接（{len(old_connections)}个）...")
            for conn in old_connections:
                db.delete(conn)
            db.commit()
        
        # 创建数据库服务
        db_service = DatabaseService(db)
        
        # 创建示例数据库连接
        print("创建示例数据库连接...")
        connection = await db_service.create_connection(
            name="示例数据库 - chatbi_demo",
            description="包含销售记录和客户信息的示例数据库，用于测试ChatBI查询功能",
            host="localhost",
            port=3306,
            database_name="chatbi_demo",
            username="chatbi",
            password="chatbipassword",
            created_by=str(admin_user.id)
        )
        
        print()
        print("=" * 60)
        print("✅ 示例数据库连接创建成功！")
        print("=" * 60)
        print()
        print("📋 连接信息:")
        print(f"  名称: {connection.name}")
        print(f"  ID: {connection.id}")
        print(f"  主机: {connection.host}:{connection.port}")
        print(f"  数据库: {connection.database_name}")
        print()
        
        # 测试连接
        print("测试数据库连接...")
        is_connected = await db_service.test_connection(connection.id)
        
        if is_connected:
            print("✅ 数据库连接测试成功！")
            print()
            print("💡 现在可以在界面上选择此数据库进行查询：")
            print("  - 今年的总销售额是多少？")
            print("  - 各个产品类别的销售情况")
            print("  - 北京地区的销售排名")
            print("  - 显示销售额最高的前10个订单")
            print()
            return True
        else:
            print("⚠️  数据库连接测试失败")
            return False
            
    except Exception as e:
        print(f"❌ 错误: {e}")
        import traceback
        traceback.print_exc()
        db.rollback()
        return False
    finally:
        db.close()


if __name__ == "__main__":
    success = asyncio.run(add_demo_connection())
    exit(0 if success else 1)

