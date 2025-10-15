#!/bin/bash

echo "🔐 创建ChatBI管理员用户"
echo ""

cd /Users/fayespica/git/FayeSpica/chatbi-poc-spec-kit/chatbi-server

# 激活虚拟环境
source venv/bin/activate

# 设置环境变量
export DATABASE_URL="mysql+pymysql://chatbi:chatbipassword@localhost:3306/chatbi"

echo "📊 检查数据库连接..."
python3 << 'PYTHON_SCRIPT'
from sqlalchemy import create_engine, text
import os

try:
    engine = create_engine(os.getenv('DATABASE_URL'))
    with engine.connect() as conn:
        result = conn.execute(text("SELECT 1"))
        print("✅ 数据库连接成功")
except Exception as e:
    print(f"❌ 数据库连接失败: {e}")
    print("请确保Docker服务已启动（docker-compose up -d）")
    exit(1)
PYTHON_SCRIPT

if [ $? -ne 0 ]; then
    exit 1
fi

echo ""
echo "👤 创建管理员用户..."
python3 << 'PYTHON_SCRIPT'
import sys
import uuid
from datetime import datetime
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
import os

# 导入模型
sys.path.insert(0, '/Users/fayespica/git/FayeSpica/chatbi-poc-spec-kit/chatbi-server')
from src.models.user import User
from src.core.security import get_password_hash

# 创建数据库会话
engine = create_engine(os.getenv('DATABASE_URL'))
SessionLocal = sessionmaker(bind=engine)
db = SessionLocal()

try:
    # 检查是否已存在admin用户
    existing_user = db.query(User).filter(User.username == "admin").first()
    
    if existing_user:
        print("⚠️  admin用户已存在，删除旧用户...")
        db.delete(existing_user)
        db.commit()
    
    # 创建新的admin用户
    admin_user = User(
        id=str(uuid.uuid4()),
        username="admin",
        email="admin@chatbi.local",
        full_name="系统管理员",
        hashed_password=get_password_hash("admin123"),
        role="admin",
        is_active=True,
        created_at=datetime.utcnow(),
        updated_at=datetime.utcnow()
    )
    
    db.add(admin_user)
    db.commit()
    
    print("✅ 管理员用户创建成功！")
    print("")
    print("📋 登录信息：")
    print("   用户名: admin")
    print("   密码: admin123")
    print("   角色: admin")
    
except Exception as e:
    print(f"❌ 创建用户失败: {e}")
    db.rollback()
    sys.exit(1)
finally:
    db.close()
PYTHON_SCRIPT

echo ""
echo "🎉 完成！现在可以使用 admin/admin123 登录了"

