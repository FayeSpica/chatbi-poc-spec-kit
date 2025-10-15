#!/bin/bash

echo "🔐 ChatBI - 创建管理员用户"
echo ""

# 检查Docker
echo "📋 步骤1：检查Docker服务..."
if ! docker ps > /dev/null 2>&1; then
    echo "❌ Docker未运行！"
    echo ""
    echo "请先执行以下操作："
    echo "1. 打开 Docker Desktop 应用"
    echo "2. 等待Docker完全启动（菜单栏图标不再旋转）"
    echo "3. 再次运行此脚本"
    echo ""
    exit 1
fi
echo "✅ Docker正在运行"

# 启动Docker服务（如果未启动）
echo ""
echo "📋 步骤2：启动/检查MySQL服务..."
cd /Users/fayespica/git/FayeSpica/chatbi-poc-spec-kit

if ! docker ps | grep -q chatbi-mysql; then
    echo "   启动Docker服务..."
    docker-compose up -d
    echo "   等待MySQL完全启动..."
    sleep 15
else
    echo "✅ MySQL已在运行"
fi

# 测试数据库连接
echo ""
echo "📋 步骤3：测试数据库连接..."
for i in {1..10}; do
    if docker exec chatbi-mysql mysql -uchatbi -pchatbipassword -e "SELECT 1" chatbi > /dev/null 2>&1; then
        echo "✅ 数据库连接成功"
        break
    fi
    if [ $i -eq 10 ]; then
        echo "❌ 数据库连接失败，请检查Docker服务"
        exit 1
    fi
    echo "   等待数据库启动... ($i/10)"
    sleep 2
done

# 创建admin用户
echo ""
echo "📋 步骤4：创建管理员用户..."
cd chatbi-server
source venv/bin/activate
export DATABASE_URL="mysql+pymysql://chatbi:chatbipassword@localhost:3306/chatbi"

python3 << 'PYTHON_SCRIPT'
import sys
import uuid
from datetime import datetime
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
import os

sys.path.insert(0, '/Users/fayespica/git/FayeSpica/chatbi-poc-spec-kit/chatbi-server')

try:
    from src.models.user import User
    from src.core.security import get_password_hash
    
    print("   连接数据库...")
    engine = create_engine(os.getenv('DATABASE_URL'))
    SessionLocal = sessionmaker(bind=engine)
    db = SessionLocal()
    
    # 检查并删除旧的admin用户
    existing = db.query(User).filter(User.username == "admin").first()
    if existing:
        print("   删除旧的admin用户...")
        db.delete(existing)
        db.commit()
    
    # 创建新admin用户
    print("   创建新的admin用户...")
    admin = User(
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
    db.add(admin)
    db.commit()
    
    print("")
    print("✅ 管理员用户创建成功！")
    print("")
    print("=" * 50)
    print("🔑 登录信息")
    print("=" * 50)
    print("   用户名: admin")
    print("   密码:   admin123")
    print("   角色:   管理员 (admin)")
    print("=" * 50)
    
    db.close()
    
except Exception as e:
    print(f"❌ 创建用户失败: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
PYTHON_SCRIPT

if [ $? -eq 0 ]; then
    echo ""
    echo "🎉 完成！您现在可以使用 admin/admin123 登录系统了"
    echo ""
    echo "📍 访问地址："
    echo "   前端: http://localhost:3000"
    echo "   API文档: http://localhost:8000/docs"
else
    echo ""
    echo "❌ 创建用户时出错，请查看上面的错误信息"
    exit 1
fi
PYTHON_SCRIPT

echo ""

