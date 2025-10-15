#!/bin/bash

echo "🚀 启动ChatBI后端（无代理模式）"
echo ""

cd /Users/fayespica/git/FayeSpica/chatbi-poc-spec-kit/chatbi-server

# 激活虚拟环境
source venv/bin/activate

echo "✅ 使用干净环境（完全禁用代理）"
echo ""
echo "配置信息："
echo "  - DATABASE_URL: mysql+pymysql://chatbi:chatbipassword@localhost:3306/chatbi"
echo "  - OLLAMA_URL: http://localhost:11434"
echo "  - OLLAMA_MODEL: qwen2.5:7b"
echo "  - 代理: 已完全禁用"
echo ""
echo "📡 启动uvicorn服务器..."
echo ""

# 使用env -i创建干净环境，只设置必需的环境变量
env -i \
  PATH="$PATH" \
  HOME="$HOME" \
  PWD="$PWD" \
  VIRTUAL_ENV="$VIRTUAL_ENV" \
  no_proxy="localhost,127.0.0.1,11434" \
  NO_PROXY="localhost,127.0.0.1,11434" \
  DATABASE_URL="mysql+pymysql://chatbi:chatbipassword@localhost:3306/chatbi" \
  REDIS_URL="redis://localhost:6379/0" \
  OLLAMA_URL="http://localhost:11434" \
  OLLAMA_MODEL="qwen2.5:7b" \
  JWT_SECRET_KEY="your-secret-key-change-in-production" \
  JWT_ALGORITHM="HS256" \
  JWT_ACCESS_TOKEN_EXPIRE_MINUTES="1440" \
  ENCRYPTION_KEY="PdeuGD8nb4CM8d1GXs4NVpv_RGo83NjtuTCQtXq7moo=" \
  LOG_LEVEL="INFO" \
  CORS_ORIGINS='["http://localhost:3000","http://localhost:5173"]' \
  python3 -m uvicorn src.main:app --reload --host 0.0.0.0 --port 8000

