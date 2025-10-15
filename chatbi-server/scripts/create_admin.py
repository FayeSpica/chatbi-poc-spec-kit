"""
创建初始管理员用户脚本

在首次部署时运行，创建默认管理员账户
"""
import sys
import os

# 添加项目根目录到路径
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from sqlalchemy.orm import Session
from src.core.database import SessionLocal
from src.models.user import User, UserRole
from src.core.security import hash_password


def create_admin_user():
    """创建默认管理员用户"""
    db: Session = SessionLocal()
    
    try:
        # 检查是否已存在admin用户
        existing_admin = db.query(User).filter(
            User.username == "admin"
        ).first()
        
        if existing_admin:
            print("⚠️  管理员用户已存在")
            return
        
        # 创建管理员用户
        admin_user = User(
            username="admin",
            email="admin@chatbi.example.com",
            hashed_password=hash_password("admin123"),
            role=UserRole.ADMIN,
            is_active=True
        )
        
        db.add(admin_user)
        db.commit()
        
        print("✅ 成功创建管理员用户")
        print(f"   用户名: admin")
        print(f"   密码: admin123")
        print(f"   ⚠️  请在生产环境中修改密码！")
        
    except Exception as e:
        print(f"❌ 创建管理员用户失败: {str(e)}")
        db.rollback()
    finally:
        db.close()


if __name__ == "__main__":
    create_admin_user()

