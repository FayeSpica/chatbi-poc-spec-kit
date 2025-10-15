# ChatBI Server - 后端服务

ChatBI系统的后端API服务，基于FastAPI构建。

## 🏗️ 架构

采用分层架构设计：

- **models/** - SQLAlchemy ORM数据模型
- **schemas/** - Pydantic请求/响应验证模式
- **services/** - 业务逻辑层
- **api/** - API路由和端点
- **core/** - 核心工具（安全、数据库、日志、Ollama客户端）
- **utils/** - 通用工具函数

## 🚀 快速开始

```bash
# 创建虚拟环境
python3.11 -m venv venv
source venv/bin/activate

# 安装依赖
pip install -r requirements.txt
pip install -r requirements-dev.txt

# 配置环境变量（复制.env.example为.env并编辑）

# 运行数据库迁移
alembic upgrade head

# 启动开发服务器
uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
```

API文档：http://localhost:8000/docs

## 🧪 测试

```bash
# 运行所有测试
pytest

# 运行带覆盖率的测试
pytest --cov=src --cov-report=html

# 运行特定类型的测试
pytest -m unit          # 单元测试
pytest -m integration   # 集成测试
pytest -m contract      # 契约测试
```

覆盖率要求：
- 整体：≥80%
- 核心服务（查询处理、语义转换）：≥95%

## 📦 主要依赖

- FastAPI - Web框架
- SQLAlchemy - ORM
- Pydantic - 数据验证
- Ollama - 语言模型集成
- Redis - 会话缓存
- Alembic - 数据库迁移

查看完整依赖列表: [requirements.txt](requirements.txt)

## 🔒 安全

- 密码使用bcrypt哈希
- 数据库连接密码AES-256加密
- JWT令牌认证
- SQL注入防护
- RBAC权限控制

