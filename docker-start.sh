#!/bin/bash

echo "🚀 ChatBI Docker 一键启动脚本"
echo ""

# 检查Docker是否运行
echo "📋 检查Docker服务..."
if ! docker ps > /dev/null 2>&1; then
    echo "❌ Docker未运行！"
    echo "   请先启动Docker Desktop"
    exit 1
fi
echo "✅ Docker正在运行"

# 检查系统Ollama
echo ""
echo "📋 检查系统Ollama服务..."
if curl -s http://localhost:11434/ > /dev/null 2>&1; then
    echo "✅ 系统Ollama正在运行"
    echo "   可用模型: $(ollama list | tail -n +2 | wc -l | tr -d ' ') 个"
else
    echo "⚠️  系统Ollama未运行"
    echo "   请在另一个终端运行: ollama serve"
    read -p "   是否继续启动其他服务？(y/n) " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        exit 1
    fi
fi

# 停止旧的本地进程
echo ""
echo "📋 清理旧的本地进程..."
pkill -9 -f "uvicorn.*8000" 2>/dev/null && echo "   ✓ 停止了旧的后端进程"
lsof -ti:3000 | xargs kill -9 2>/dev/null && echo "   ✓ 停止了旧的前端进程"
lsof -ti:8000 | xargs kill -9 2>/dev/null
sleep 2
echo "✅ 清理完成"

# 停止旧的Docker容器
echo ""
echo "📋 停止旧的Docker容器..."
docker-compose down
echo "✅ 旧容器已停止"

# 构建并启动服务
echo ""
echo "📋 构建并启动所有服务..."
echo "   这可能需要几分钟（首次构建）..."
docker-compose up -d --build

# 等待服务启动
echo ""
echo "📋 等待服务启动..."
sleep 15

# 检查服务状态
echo ""
echo "=== 服务状态 ==="
docker-compose ps

echo ""
echo "=== 检查服务健康 ==="

# 检查MySQL
if docker exec chatbi-mysql mysqladmin ping -h localhost --silent 2>/dev/null; then
    echo "✅ MySQL: 运行正常"
else
    echo "❌ MySQL: 未就绪"
fi

# 检查Redis
if docker exec chatbi-redis redis-cli ping 2>/dev/null | grep -q PONG; then
    echo "✅ Redis: 运行正常"
else
    echo "❌ Redis: 未就绪"
fi

# 检查后端
sleep 5
if curl -s http://localhost:8000/health > /dev/null 2>&1; then
    echo "✅ 后端API: 运行正常 (http://localhost:8000)"
else
    echo "⚠️  后端API: 启动中... (稍后访问 http://localhost:8000/docs)"
fi

# 检查前端
if curl -s http://localhost:3000 > /dev/null 2>&1; then
    echo "✅ 前端UI: 运行正常 (http://localhost:3000)"
else
    echo "⚠️  前端UI: 启动中... (稍后访问 http://localhost:3000)"
fi

echo ""
echo "🎉 启动完成！"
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
echo "   所有服务: docker-compose logs -f"
echo "   后端: docker-compose logs -f chatbi-server"
echo "   前端: docker-compose logs -f chatbi-ui"
echo ""
echo "🛑 停止服务："
echo "   docker-compose down"
echo ""

