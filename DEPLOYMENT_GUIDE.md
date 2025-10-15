# ChatBI 部署指南

## 🏗️ 部署架构

ChatBI支持灵活的部署方式：

| 组件 | Docker | 本地 | 推荐 |
|------|--------|------|------|
| MySQL | ✅ | ❌ | **Docker** |
| Redis | ✅ | ❌ | **Docker** |
| Ollama | ❌ | ✅ | **系统本地** |
| 后端 | ✅ | ✅ | **可选** |
| 前端 | ✅ | ✅ | **可选** |

## 🚀 快速启动

### 方案一：混合模式（推荐，开发快速）

**数据库用Docker，应用用本地**

```bash
# 1. 启动Docker服务（MySQL和Redis）
docker-compose up -d mysql redis

# 2. 确保Ollama运行
ollama serve

# 3. 启动后端（新终端）
cd chatbi-server
source venv/bin/activate
export no_proxy="localhost,127.0.0.1"
export DATABASE_URL="mysql+pymysql://chatbi:chatbipassword@localhost:3306/chatbi"
uvicorn src.main:app --reload --host 0.0.0.0 --port 8000

# 4. 启动前端（新终端）
cd chatbi-ui
npm run dev
```

**优点**：
- ✅ 热重载快速
- ✅ 容易调试
- ✅ 不需要重新构建Docker镜像

### 方案二：完全Docker模式

**所有服务都在Docker中**

```bash
# 一键启动所有服务
docker-compose up -d --build

# 查看日志
docker-compose logs -f
```

**前提条件**：
- ✅ 网络稳定（需要下载依赖包）
- ✅ 第一次构建需要10-15分钟

**优点**：
- ✅ 环境一致
- ✅ 一键部署
- ✅ 适合生产环境

### 方案三：仅Docker数据库

**只用Docker运行数据库和缓存**

```bash
# 只启动数据库
docker-compose up -d mysql redis

# 然后手动启动其他服务（见方案一步骤3-4）
```

## 📋 详细说明

### 1. Docker服务管理

```bash
# 启动所有服务
docker-compose up -d

# 启动指定服务
docker-compose up -d mysql redis

# 停止所有服务
docker-compose down

# 停止并删除数据
docker-compose down -v

# 重启服务
docker-compose restart

# 查看日志
docker-compose logs -f [服务名]

# 进入容器
docker exec -it chatbi-mysql bash
docker exec -it chatbi-redis redis-cli
```

### 2. 本地服务管理

**后端**:
```bash
cd chatbi-server
source venv/bin/activate

# 设置环境变量
export no_proxy="localhost,127.0.0.1"
export DATABASE_URL="mysql+pymysql://chatbi:chatbipassword@localhost:3306/chatbi"
export OLLAMA_URL="http://localhost:11434"
export OLLAMA_MODEL="qwen2.5:7b"

# 启动
uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
```

**前端**:
```bash
cd chatbi-ui
npm run dev
```

### 3. Ollama管理

```bash
# 启动Ollama服务
ollama serve

# 列出已安装模型
ollama list

# 下载模型
ollama pull qwen2.5:7b

# 测试模型
curl http://localhost:11434/api/generate -d '{
  "model": "qwen2.5:7b",
  "prompt": "你好"
}'
```

## 🔧 配置说明

### 环境变量

创建 `.env` 文件（可选）：

```bash
# 数据库配置
MYSQL_ROOT_PASSWORD=rootpassword
MYSQL_DATABASE=chatbi
MYSQL_USER=chatbi
MYSQL_PASSWORD=chatbipassword

# Ollama配置
OLLAMA_MODEL=qwen2.5:7b

# JWT配置
JWT_SECRET_KEY=your-secret-key-change-in-production
ENCRYPTION_KEY=your-32-byte-encryption-key-here!!
```

### Docker构建优化

如果构建失败（网络问题），可以：

1. **使用国内镜像**（修改Dockerfile）:
   ```dockerfile
   # 使用清华源
   RUN sed -i 's/deb.debian.org/mirrors.tuna.tsinghua.edu.cn/g' /etc/apt/sources.list.d/debian.sources
   ```

2. **重试构建**:
   ```bash
   docker-compose build --no-cache chatbi-server
   ```

3. **使用本地运行**（推荐）

## 📊 服务端口

| 服务 | 端口 | 访问地址 |
|------|------|----------|
| MySQL | 3306 | localhost:3306 |
| Redis | 6379 | localhost:6379 |
| Ollama | 11434 | http://localhost:11434 |
| 后端API | 8000 | http://localhost:8000 |
| API文档 | 8000 | http://localhost:8000/docs |
| 前端UI | 3000 | http://localhost:3000 |

## 🔑 默认凭据

```
数据库:
  Host: localhost
  Port: 3306
  Database: chatbi
  Username: chatbi
  Password: chatbipassword

应用登录:
  用户名: admin
  密码: admin123
```

## 🐛 故障排除

### Docker构建失败

**错误**: `502 Bad Gateway` 或网络超时

**解决**:
```bash
# 1. 稍后重试
docker-compose build --no-cache

# 2. 或使用本地模式（推荐）
docker-compose up -d mysql redis
# 然后本地启动后端和前端
```

### 端口被占用

**错误**: `Address already in use`

**解决**:
```bash
# 查找占用进程
lsof -i:8000  # 后端
lsof -i:3000  # 前端
lsof -i:3306  # MySQL

# 杀掉进程
kill -9 <PID>

# 或者修改端口
# 编辑 docker-compose.yml 中的 ports 配置
```

### Ollama连接失败

**错误**: 后端无法连接Ollama

**解决**:
```bash
# 1. 确保Ollama运行
ps aux | grep ollama

# 2. 如果没运行，启动它
ollama serve

# 3. 测试连接
curl http://localhost:11434/
```

### 数据库连接失败

**错误**: `Can't connect to MySQL server`

**解决**:
```bash
# 1. 检查MySQL容器
docker ps | grep mysql

# 2. 如果未运行，启动它
docker-compose up -d mysql

# 3. 等待就绪
docker-compose logs -f mysql
```

## 🎯 推荐工作流

**日常开发**:
```bash
# 启动Docker数据库（只需一次）
docker-compose up -d mysql redis

# 确保Ollama运行
ollama serve &

# 启动后端（新终端，支持热重载）
cd chatbi-server && source venv/bin/activate
export no_proxy="localhost,127.0.0.1"
export DATABASE_URL="mysql+pymysql://chatbi:chatbipassword@localhost:3306/chatbi"
uvicorn src.main:app --reload --host 0.0.0.0 --port 8000

# 启动前端（新终端，支持热重载）
cd chatbi-ui && npm run dev
```

**生产部署**:
```bash
# 使用Docker Compose一键部署
docker-compose up -d --build

# 或者使用生产版配置
docker-compose -f docker-compose.prod.yml up -d
```

## 📚 相关文档

- `QUICK_START.md` - 快速启动指南
- `docker-start.sh` - 一键Docker启动脚本
- `docker-compose.yml` - Docker服务配置

---

**当前推荐配置**：
- 🐳 Docker: MySQL + Redis
- 💻 本地: 后端 + 前端 + Ollama
- 理由: 开发便捷，热重载快，无需重复构建镜像

