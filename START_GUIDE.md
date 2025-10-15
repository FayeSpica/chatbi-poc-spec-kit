# ChatBI系统启动指南

## 问题诊断

您遇到的404错误是因为：
1. **Docker服务未运行** - MySQL数据库需要Docker
2. **系统代理配置** - 需要配置no_proxy绕过localhost

## 完整启动步骤

### 第一步：启动Docker Desktop

1. 打开 Docker Desktop 应用程序
2. 等待Docker完全启动（右上角鲸鱼图标不再闪烁）

### 第二步：启动Docker服务

```bash
cd /Users/fayespica/git/FayeSpica/chatbi-poc-spec-kit
docker-compose up -d
```

等待服务启动完成（约30秒），检查服务状态：

```bash
docker ps
```

应该看到三个容器：
- chatbi-mysql
- chatbi-redis
- chatbi-ollama

### 第三步：下载Ollama模型（首次）

```bash
docker exec chatbi-ollama ollama pull codellama:7b-instruct
```

### 第四步：配置环境（解决代理问题）

在您的shell中添加no_proxy配置：

```bash
export no_proxy="localhost,127.0.0.1"
export NO_PROXY="localhost,127.0.0.1"
```

**永久配置**：将上述命令添加到 `~/.zshrc` 文件末尾：

```bash
echo 'export no_proxy="localhost,127.0.0.1"' >> ~/.zshrc
echo 'export NO_PROXY="localhost,127.0.0.1"' >> ~/.zshrc
source ~/.zshrc
```

### 第五步：启动后端服务

```bash
cd /Users/fayespica/git/FayeSpica/chatbi-poc-spec-kit/chatbi-server
source venv/bin/activate
python3 -m uvicorn src.main:app --reload --host 127.0.0.1 --port 8000
```

在新终端窗口中测试：

```bash
export no_proxy="localhost,127.0.0.1"
curl http://127.0.0.1:8000/health
```

应该看到：`{"status":"healthy"}`

### 第六步：启动前端服务

在新终端窗口：

```bash
cd /Users/fayespica/git/FayeSpica/chatbi-poc-spec-kit/chatbi-ui
npm run dev
```

## 访问系统

- **前端界面**: http://localhost:3000
- **后端API文档**: http://localhost:8000/docs
- **后端Redoc文档**: http://localhost:8000/redoc

## 默认登录凭据

- **用户名**: admin
- **密码**: admin123

## 常见问题

### 1. 登录返回404

**原因**：Docker服务未启动，数据库无法连接

**解决**：按照上述步骤启动Docker和所有服务

### 2. curl返回502 Bad Gateway

**原因**：系统代理配置导致localhost请求被代理

**解决**：配置no_proxy环境变量（见第四步）

### 3. 端口被占用

**清理端口**：

```bash
# 清理8000端口（后端）
lsof -ti:8000 | xargs kill -9

# 清理3000端口（前端）
lsof -ti:3000 | xargs kill -9
```

### 4. Docker容器冲突

**重置Docker服务**：

```bash
cd /Users/fayespica/git/FayeSpica/chatbi-poc-spec-kit
docker-compose down
docker-compose up -d
```

## 快速启动脚本

创建一个一键启动脚本：

```bash
# 创建启动脚本
cat > /Users/fayespica/git/FayeSpica/chatbi-poc-spec-kit/quickstart.sh << 'SCRIPT'
#!/bin/bash

echo "🚀 ChatBI快速启动脚本"
echo ""

# 检查Docker
echo "1️⃣ 检查Docker服务..."
if ! docker ps > /dev/null 2>&1; then
    echo "❌ Docker未运行！请先启动Docker Desktop"
    exit 1
fi
echo "✅ Docker正在运行"

# 启动Docker服务
echo ""
echo "2️⃣ 启动Docker服务..."
cd /Users/fayespica/git/FayeSpica/chatbi-poc-spec-kit
docker-compose up -d
sleep 5
echo "✅ Docker服务已启动"

# 配置代理绕过
echo ""
echo "3️⃣ 配置环境..."
export no_proxy="localhost,127.0.0.1"
export NO_PROXY="localhost,127.0.0.1"
echo "✅ 代理配置完成"

# 启动后端
echo ""
echo "4️⃣ 启动后端服务..."
cd chatbi-server
source venv/bin/activate
nohup python3 -m uvicorn src.main:app --reload --host 127.0.0.1 --port 8000 > /tmp/chatbi-backend.log 2>&1 &
sleep 8

# 测试后端
if curl -s http://127.0.0.1:8000/health > /dev/null; then
    echo "✅ 后端服务启动成功"
else
    echo "❌ 后端服务启动失败，请查看日志：tail -f /tmp/chatbi-backend.log"
    exit 1
fi

# 启动前端
echo ""
echo "5️⃣ 启动前端服务..."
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
SCRIPT

chmod +x /Users/fayespica/git/FayeSpica/chatbi-poc-spec-kit/quickstart.sh
```

使用方法：

```bash
/Users/fayespica/git/FayeSpica/chatbi-poc-spec-kit/quickstart.sh
```

## 停止服务

停止所有服务：

```bash
# 停止后端和前端
pkill -f uvicorn
pkill -f "npm run dev"

# 停止Docker服务
cd /Users/fayespica/git/FayeSpica/chatbi-poc-spec-kit
docker-compose down
```

