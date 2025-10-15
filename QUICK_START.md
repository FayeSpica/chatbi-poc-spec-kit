# ChatBI 快速启动指南

## 📋 系统架构

ChatBI现在使用以下架构：
- **MySQL**: Docker容器运行
- **Redis**: Docker容器运行  
- **Ollama**: 使用系统本地服务（不在Docker中）
- **后端**: 本地Python进程
- **前端**: 本地Node.js进程

## 🚀 启动步骤

### 1. 启动Docker服务（仅MySQL和Redis）

```bash
cd /Users/fayespica/git/FayeSpica/chatbi-poc-spec-kit
docker-compose up -d mysql redis
```

### 2. 确保系统Ollama运行

```bash
# 检查Ollama状态
curl http://localhost:11434/

# 如果未运行，启动Ollama
ollama serve

# 查看已安装的模型
ollama list
```

当前系统已安装的模型：
- qwen2.5:7b
- llama3.1:8b
- qwen3:8b
- gpt-oss:20b
- deepseek-r1:1.5b

### 3. 启动后端

```bash
cd /Users/fayespica/git/FayeSpica/chatbi-poc-spec-kit/chatbi-server
source venv/bin/activate
export no_proxy="localhost,127.0.0.1"
export DATABASE_URL="mysql+pymysql://chatbi:chatbipassword@localhost:3306/chatbi"
python3 -m uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
```

### 4. 启动前端（新终端）

```bash
cd /Users/fayespica/git/FayeSpica/chatbi-poc-spec-kit/chatbi-ui
npm run dev
```

## 🔑 登录信息

```
用户名: admin
密码: admin123
邮箱: admin@example.com
```

## 🌐 访问地址

- **前端**: http://localhost:3000
- **后端API**: http://localhost:8000
- **API文档**: http://localhost:8000/docs
- **系统Ollama**: http://localhost:11434

## 🛠️ 配置说明

### Ollama配置

后端会自动连接到 `http://localhost:11434`（系统Ollama）

如需修改Ollama模型，编辑 `chatbi-server/src/config.py`:
```python
OLLAMA_MODEL: str = "qwen2.5:7b"  # 或其他已安装的模型
```

可用模型建议：
- **qwen2.5:7b** - 推荐，性能好速度快
- **llama3.1:8b** - Meta官方模型
- **deepseek-r1:1.5b** - 轻量级，速度最快

### 环境变量

后端启动时需要设置：
```bash
export no_proxy="localhost,127.0.0.1"  # 绕过代理
export DATABASE_URL="mysql+pymysql://chatbi:chatbipassword@localhost:3306/chatbi"
```

## 🔧 常见问题

### 1. Ollama未运行

**错误**: 后端无法连接到Ollama

**解决**:
```bash
# 启动系统Ollama
ollama serve

# 或在新终端窗口运行
```

### 2. Docker服务未启动

**错误**: 数据库连接失败

**解决**:
```bash
# 启动Docker Desktop（手动）
# 然后运行
docker-compose up -d mysql redis
```

### 3. 端口被占用

**清理端口**:
```bash
# 清理8000端口（后端）
lsof -ti:8000 | xargs kill -9

# 清理3000端口（前端）
lsof -ti:3000 | xargs kill -9
```

## 📊 系统检查

运行以下命令检查所有服务状态：

```bash
# 检查Docker服务
docker ps | grep chatbi

# 检查Ollama
curl http://localhost:11434/

# 检查后端
curl http://localhost:8000/health

# 检查前端
curl http://localhost:3000
```

## 🎯 优势

使用系统Ollama的优势：
- ✅ 更快的启动速度（不需要拉取Docker镜像）
- ✅ 更好的性能（直接访问系统资源）
- ✅ 模型共享（可与其他项目共用）
- ✅ 更简单的模型管理（使用 `ollama` 命令）

## 📝 注意事项

1. **代理设置**: 确保设置了 `no_proxy` 环境变量
2. **Ollama服务**: 必须保持 `ollama serve` 在后台运行
3. **模型选择**: 可以在配置中更换为任何已安装的模型
4. **Docker**: 只需运行MySQL和Redis，无需Ollama容器

---

**快速启动命令**:
```bash
# 终端1: Docker服务
docker-compose up -d mysql redis

# 终端2: 后端
cd chatbi-server && source venv/bin/activate && export no_proxy="localhost,127.0.0.1" && export DATABASE_URL="mysql+pymysql://chatbi:chatbipassword@localhost:3306/chatbi" && uvicorn src.main:app --reload --host 0.0.0.0 --port 8000

# 终端3: 前端  
cd chatbi-ui && npm run dev

# 确保Ollama在运行
ollama serve  # 如果还没运行的话
```

