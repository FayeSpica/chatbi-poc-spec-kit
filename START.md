# ChatBI 启动指南

## ⚡ 快速启动（三步走）

### 步骤1：启动Docker服务

```bash
cd /Users/fayespica/git/FayeSpica/chatbi-poc-spec-kit
docker-compose up -d mysql redis
```

### 步骤2：启动后端（新终端窗口）

**⚠️ 重要：必须禁用代理！**

```bash
cd /Users/fayespica/git/FayeSpica/chatbi-poc-spec-kit/chatbi-server

# 激活虚拟环境
source venv/bin/activate

# 清除所有代理（非常重要！）
unset http_proxy
unset https_proxy
unset HTTP_PROXY
unset HTTPS_PROXY
unset all_proxy
unset ALL_PROXY

# 设置no_proxy
export no_proxy="localhost,127.0.0.1,11434"
export NO_PROXY="localhost,127.0.0.1,11434"

# 设置数据库和Ollama配置
export DATABASE_URL="mysql+pymysql://chatbi:chatbipassword@localhost:3306/chatbi"
export OLLAMA_URL="http://localhost:11434"
export OLLAMA_MODEL="qwen2.5:7b"

# 启动后端
python3 -m uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
```

### 步骤3：启动前端（新终端窗口）

```bash
cd /Users/fayespica/git/FayeSpica/chatbi-poc-spec-kit/chatbi-ui
npm run dev
```

---

## 🎯 或使用启动脚本

**后端启动脚本**（自动配置无代理）:
```bash
./start-backend-no-proxy.sh
```

**前端启动**（新终端）:
```bash
cd chatbi-ui && npm run dev
```

---

## 🔑 登录信息

```
用户名: admin
密码: admin123
```

## 🌐 访问地址

- **前端UI**: http://localhost:3000
- **后端API文档**: http://localhost:8000/docs
- **后端健康检查**: http://localhost:8000/health

---

## 🔧 重要配置说明

### ⚠️ 关键：代理设置

**必须确保后端不走代理**，否则会导致：
- ❌ Ollama连接失败
- ❌ 查询超时
- ❌ 30秒timeout错误

**正确配置**：
```bash
# 启动后端前，在同一终端执行：
unset http_proxy https_proxy HTTP_PROXY HTTPS_PROXY all_proxy ALL_PROXY
export no_proxy="localhost,127.0.0.1,11434"
export NO_PROXY="localhost,127.0.0.1,11434"
```

### 📊 超时配置

已优化超时时间：
- **前端API超时**: 120秒（从30秒增加）
- **后端查询超时**: 30秒（配置中）
- **Ollama生成**: 受模型和prompt长度影响

### 🤖 Ollama模型选择

当前配置使用 `qwen2.5:7b`，推荐模型：

| 模型 | 大小 | 速度 | 推荐场景 |
|------|------|------|----------|
| **qwen2.5:7b** | 7B | ⚡⚡⚡ | **推荐，速度快质量好** |
| deepseek-r1:1.5b | 1.5B | ⚡⚡⚡⚡ | 最快，适合测试 |
| llama3.1:8b | 8B | ⚡⚡ | 质量好，稍慢 |

**切换模型**：
```bash
# 启动后端时设置
export OLLAMA_MODEL="deepseek-r1:1.5b"  # 使用更快的模型
```

---

## 🐛 故障排除

### 问题1: "timeout of 30000ms exceeded"

**原因**: 
- 后端走了代理导致Ollama连接慢
- Ollama模型响应慢
- 前端超时时间太短

**解决**:
```bash
# 1. 确保后端无代理（最重要！）
# 重启后端前执行：
unset http_proxy https_proxy all_proxy
export no_proxy="localhost,127.0.0.1,11434"

# 2. 使用更快的模型
export OLLAMA_MODEL="deepseek-r1:1.5b"

# 3. 前端超时已增加到120秒
```

### 问题2: "UUID version 4 expected"

**原因**: 数据库使用CHAR(36)存储UUID

**解决**: ✅ 已修复，schemas已改为str类型

### 问题3: "Not authenticated"

**原因**: Token保存顺序错误

**解决**: ✅ 已修复，登录后先保存token再获取用户信息

### 问题4: 端口被占用

**清理端口**:
```bash
# 清理8000端口
lsof -ti:8000 | xargs kill -9

# 清理3000端口  
lsof -ti:3000 | xargs kill -9
```

---

## 📋 服务管理

### 查看日志

```bash
# Docker服务日志
docker-compose logs -f mysql
docker-compose logs -f redis

# 后端日志（如果后台运行）
tail -f /tmp/backend-final.log

# 前端日志（如果后台运行）
tail -f /tmp/frontend-hybrid.log
```

### 停止服务

```bash
# 停止Docker
docker-compose down

# 停止后端
pkill -f uvicorn

# 停止前端
pkill -f vite
```

### 检查状态

```bash
# Docker服务
docker ps | grep chatbi

# 后端进程
ps aux | grep uvicorn

# 前端进程
ps aux | grep vite

# Ollama服务
curl http://localhost:11434/
```

---

## 🎯 性能优化建议

1. **使用轻量级模型**: `deepseek-r1:1.5b` 速度最快
2. **确保无代理**: 后端启动时必须清除代理环境变量
3. **限制prompt长度**: 避免发送超长问题
4. **使用会话上下文**: 减少重复计算

---

## 📚 相关文档

- `QUICK_START.md` - 快速启动指南
- `DEPLOYMENT_GUIDE.md` - 部署架构说明
- `docker-compose.yml` - Docker服务配置

---

## ✅ 启动检查清单

在访问前端前，确认：

- [ ] Docker Desktop已启动
- [ ] MySQL和Redis容器运行正常 (`docker ps`)
- [ ] Ollama服务运行正常 (`curl http://localhost:11434/`)
- [ ] 后端无代理环境变量 (`env | grep -i proxy` 应该只显示no_proxy)
- [ ] 后端运行在8000端口 (`curl http://localhost:8000/health`)
- [ ] 前端运行在3000端口 (`curl http://localhost:3000`)

**全部确认后访问**: http://localhost:3000

