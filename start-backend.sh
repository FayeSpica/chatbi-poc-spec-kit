#!/bin/bash

echo "🚀 启动ChatBI后端服务..."

cd /Users/fayespica/git/FayeSpica/chatbi-poc-spec-kit/chatbi-server

# 激活虚拟环境
source venv/bin/activate

# 设置环境变量
export DATABASE_URL="mysql+pymysql://chatbi:chatbipassword@localhost:3306/chatbi"
export REDIS_URL="redis://localhost:6379/0"
export OLLAMA_URL="http://localhost:11434"
export OLLAMA_MODEL="codellama:7b-instruct"
export JWT_SECRET_KEY="09d25e094faa6ca2556c818166b7a9563b93f7099f6f0f4caa6cf63b88e8d3e7"
export JWT_ALGORITHM="HS256"
export JWT_ACCESS_TOKEN_EXPIRE_MINUTES="1440"
export ENCRYPTION_KEY="xK8vN2mP5qT9wB3yE6hJ4lR7uF1sA0dG8vN2mP5qT9wB"
export LOG_LEVEL="INFO"
export CORS_ORIGINS='["http://localhost:3000", "http://localhost:5173"]'

echo "✅ 环境变量已设置"
echo "📡 启动uvicorn服务器在端口8000..."

uvicorn src.main:app --reload --host 0.0.0.0 --port 8000

