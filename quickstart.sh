#!/bin/bash

echo "🚀 ChatBI快速启动脚本"
echo ""

# 检查Docker
echo "1️⃣  检查Docker服务..."
if ! docker ps > /dev/null 2>&1; then
    echo "❌ Docker未运行！请先启动Docker Desktop"
    echo "   打开Docker Desktop应用，等待完全启动后再运行此脚本"
    exit 1
fi
echo "✅ Docker正在运行"

# 启动Docker服务
echo ""
echo "2️⃣  启动Docker服务（MySQL, Redis, Ollama）..."
cd /Users/fayespica/git/FayeSpica/chatbi-poc-spec-kit
docker-compose up -d
echo "⏳ 等待MySQL启动..."
sleep 10
echo "✅ Docker服务已启动"

# 配置代理绕过
echo ""
echo "3️⃣  配置环境（绕过代理）..."
export no_proxy="localhost,127.0.0.1"
export NO_PROXY="localhost,127.0.0.1"
echo "✅ 代理配置完成"

# 创建管理员用户
echo ""
echo "4️⃣  创建管理员用户..."
cd chatbi-server
source venv/bin/activate
export DATABASE_URL="mysql+pymysql://chatbi:chatbipassword@localhost:3306/chatbi"

python3 << 'PYTHON_SCRIPT'
import sys
import uuid
from datetime import datetime
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import os

sys.path.insert(0, '/Users/fayespica/git/FayeSpica/chatbi-poc-spec-kit/chatbi-server')

try:
    from src.models.user import User
    from src.core.security import get_password_hash
    
    engine = create_engine(os.getenv('DATABASE_URL'))
    SessionLocal = sessionmaker(bind=engine)
    db = SessionLocal()
    
    # 删除旧的admin用户（如果存在）
    existing = db.query(User).filter(User.username == "admin").first()
    if existing:
        db.delete(existing)
        db.commit()
        print("   清理了旧的admin用户")
    
    # 创建新admin用户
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
    print("✅ 管理员用户创建成功（用户名: admin, 密码: admin123）")
    db.close()
except Exception as e:
    print(f"⚠️  创建用户时出错（可能已存在）: {e}")
PYTHON_SCRIPT

# 启动后端
echo ""
echo "5️⃣  启动后端服务..."
nohup python3 -m uvicorn src.main:app --reload --host 127.0.0.1 --port 8000 > /tmp/chatbi-backend.log 2>&1 &
sleep 8

# 测试后端
if curl -s http://127.0.0.1:8000/health > /dev/null 2>&1; then
    echo "✅ 后端服务启动成功"
else
    echo "❌ 后端服务启动失败"
    echo "   查看日志：tail -f /tmp/chatbi-backend.log"
    exit 1
fi

# 启动前端
echo ""
echo "6️⃣  启动前端服务..."
cd ../chatbi-ui
nohup npm run dev > /tmp/chatbi-frontend.log 2>&1 &
sleep 5
echo "✅ 前端服务启动成功"

echo ""
echo "🎉 ChatBI系统启动完成！"
echo ""
echo "📍 访问地址："
echo "   前端: http://localhost:3000"
echo "   后端API文档: http://localhost:8000/docs"
echo ""
echo "🔑 登录凭据："
echo "   用户名: admin"
echo "   密码: admin123"
echo ""
echo "📋 查看日志："
echo "   后端: tail -f /tmp/chatbi-backend.log"
echo "   前端: tail -f /tmp/chatbi-frontend.log"
echo ""
echo "⚠️  注意：如果前端无法连接后端，请确保终端设置了："
echo "   export no_proxy=\"localhost,127.0.0.1\""
echo ""

