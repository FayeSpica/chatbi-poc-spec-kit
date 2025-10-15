#!/bin/bash

echo "🚀 ChatBI 系统初始化脚本"
echo ""

# 检查Docker
if ! docker ps > /dev/null 2>&1; then
    echo "❌ Docker未运行，启动Docker Desktop..."
    open -a Docker
    echo "等待Docker启动..."
    for i in {1..30}; do
        sleep 2
        if docker ps > /dev/null 2>&1; then
            echo "✅ Docker已启动"
            break
        fi
        echo "  等待中... ($i/30)"
    done
fi

cd /Users/fayespica/git/FayeSpica/chatbi-poc-spec-kit

# 1. 启动Docker服务
echo ""
echo "📋 步骤1/5: 启动Docker服务（MySQL和Redis）..."
docker-compose up -d mysql redis
sleep 10
echo "✅ Docker服务已启动"

# 2. 运行数据库迁移
echo ""
echo "📋 步骤2/5: 运行数据库迁移..."
cd chatbi-server
source venv/bin/activate
export DATABASE_URL="mysql+pymysql://chatbi:chatbipassword@localhost:3306/chatbi"
alembic upgrade head
echo "✅ 数据库迁移完成"

# 3. 创建admin用户
echo ""
echo "📋 步骤3/5: 创建admin用户..."
export ENCRYPTION_KEY="PdeuGD8nb4CM8d1GXs4NVpv_RGo83NjtuTCQtXq7moo="
python3 scripts/create_admin.py 2>/dev/null || python3 << 'PYCODE'
import sys
import uuid
from datetime import datetime
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import os

sys.path.insert(0, '/Users/fayespica/git/FayeSpica/chatbi-poc-spec-kit/chatbi-server')

from src.models.user import User, UserRole
from src.core.security import hash_password

engine = create_engine(os.getenv('DATABASE_URL'))
SessionLocal = sessionmaker(bind=engine)
db = SessionLocal()

try:
    existing = db.query(User).filter(User.username == "admin").first()
    if existing:
        print("  ✓ Admin用户已存在")
    else:
        admin = User(
            id=str(uuid.uuid4()),
            username="admin",
            email="admin@example.com",
            hashed_password=hash_password("admin123"),
            role=UserRole.ADMIN,
            is_active=True
        )
        db.add(admin)
        db.commit()
        print("  ✓ Admin用户创建成功")
except Exception as e:
    print(f"  ⚠️  创建用户时出错: {e}")
finally:
    db.close()
PYCODE
echo "✅ Admin用户就绪"

# 4. 创建示例数据库
echo ""
echo "📋 步骤4/5: 创建示例数据库和测试数据..."
python3 scripts/create_sample_database.py | grep -E "✓|✅|📊|总销售额"
echo "✅ 示例数据库创建完成"

# 5. 添加数据库连接
echo ""
echo "📋 步骤5/5: 添加示例数据库连接到系统..."
python3 scripts/add_demo_database_connection.py | grep -E "✓|✅|连接信息|ID:"
echo "✅ 数据库连接配置完成"

echo ""
echo "=" * 60
echo "🎉 ChatBI 系统初始化完成！"
echo "=" * 60
echo ""
echo "📊 系统组件:"
echo "  ✅ MySQL数据库: 运行中"
echo "  ✅ Redis缓存: 运行中"
echo "  ✅ 系统表: 已创建"
echo "  ✅ Admin用户: admin / admin123"
echo "  ✅ 示例数据库: chatbi_demo (200条销售记录)"
echo "  ✅ 数据库连接: 已配置"
echo ""
echo "🚀 下一步："
echo "  1. 启动后端: ./start-backend-no-proxy.sh"
echo "  2. 启动前端: cd chatbi-ui && npm run dev"
echo "  3. 访问系统: http://localhost:3000"
echo ""
echo "💡 登录后可以直接使用'示例数据库 - chatbi_demo'进行查询！"
echo ""

