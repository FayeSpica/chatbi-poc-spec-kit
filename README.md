# ChatBI - 自然语言转SQL查询系统

ChatBI是一个智能的数据查询系统，使非技术用户能够使用自然语言提问来查询MySQL数据库，无需了解SQL语法。

## 🌟 核心特性

- **自然语言查询** - 用普通话提问，自动生成SQL查询
- **三层处理架构** - 自然语言 → 语义SQL → 可执行SQL
- **智能语义模型** - 将业务术语映射到数据库结构
- **基于角色的访问控制** - Reader（查询）和Admin（管理）权限
- **对话上下文支持** - 支持多轮对话和跟进问题
- **查询历史管理** - 保存、搜索和重用历史查询
- **本地部署** - 使用本地Ollama语言模型，数据不出网

## 🏗️ 系统架构

```
┌─────────────┐     自然语言问题     ┌──────────────┐
│  ChatBI UI  │ ──────────────────> │ ChatBI Server│
│   (React)   │                     │   (FastAPI)  │
└─────────────┘                     └───────┬──────┘
                                           │
                                           ↓
                        ┌──────────────────┴─────────────────┐
                        │                                    │
                        ↓                                    ↓
                  ┌──────────┐                      ┌───────────────┐
                  │  Ollama  │                      │     MySQL     │
                  │ (本地LLM) │                      │ (元数据+业务DB) │
                  └──────────┘                      └───────────────┘
                        │
                        ↓
            自然语言 → 语义SQL → 可执行SQL
```

## 📋 项目结构

```
chatbi-poc-spec-kit/
├── chatbi-server/          # 后端服务（Python + FastAPI）
│   ├── src/
│   │   ├── models/         # SQLAlchemy数据模型
│   │   ├── schemas/        # Pydantic请求/响应模式
│   │   ├── services/       # 业务逻辑服务
│   │   ├── api/            # API路由端点
│   │   ├── core/           # 核心工具（安全、数据库、日志）
│   │   └── utils/          # 工具函数
│   ├── tests/              # 测试（单元、集成、契约）
│   └── alembic/            # 数据库迁移
│
├── chatbi-ui/              # 前端应用（React + TypeScript）
│   ├── src/
│   │   ├── components/     # React组件
│   │   ├── pages/          # 页面组件
│   │   ├── services/       # API客户端
│   │   ├── stores/         # 状态管理（Zustand）
│   │   └── hooks/          # 自定义Hooks
│   └── tests/              # 前端测试
│
├── docker-compose.yml      # Docker编排配置
├── .env.example            # 环境变量模板
└── specs/                  # 规格文档
    └── 002-chatbi-chatbi-server/
        ├── spec.md         # 功能规格
        ├── plan.md         # 实施计划
        ├── data-model.md   # 数据模型
        ├── research.md     # 技术研究
        ├── tasks.md        # 任务清单
        └── contracts/      # API契约
```

## 🚀 快速开始

### 前置要求

- Docker 20.10+ 和 Docker Compose 2.0+
- Python 3.11+ （本地开发）
- Node.js 20.x+ 和 npm 9+ （本地开发）

### 一键启动

```bash
# 1. 克隆仓库
git clone <repository-url>
cd chatbi-poc-spec-kit

# 2. 配置环境变量
cp .env.example .env
# 编辑.env文件，设置密钥和密码

# 3. 启动所有服务
docker-compose up -d

# 4. 下载语言模型（首次运行）
docker exec chatbi-ollama ollama pull codellama:7b-instruct

# 5. 运行数据库迁移
docker exec chatbi-server alembic upgrade head

# 6. 创建管理员用户
docker exec chatbi-server python scripts/create_admin.py

# 7. 访问应用
# 前端: http://localhost:3000
# 后端API文档: http://localhost:8000/docs
```

默认管理员账户：
- 用户名: `admin`
- 密码: `admin123` (⚠️ 生产环境请修改)

## 💻 本地开发

### 后端开发

```bash
cd chatbi-server

# 创建虚拟环境
python3.11 -m venv venv
source venv/bin/activate

# 安装依赖
pip install -r requirements.txt
pip install -r requirements-dev.txt

# 启动开发服务器
uvicorn src.main:app --reload

# 运行测试
pytest
pytest --cov=src --cov-report=html
```

### 前端开发

```bash
cd chatbi-ui

# 安装依赖
npm install

# 启动开发服务器
npm run dev

# 运行测试
npm run test
npm run test:coverage
```

## 📚 文档

- [功能规格](specs/002-chatbi-chatbi-server/spec.md) - 完整需求文档
- [实施计划](specs/002-chatbi-chatbi-server/plan.md) - 技术架构和设计决策
- [数据模型](specs/002-chatbi-chatbi-server/data-model.md) - 数据库模式和实体关系
- [API契约](specs/002-chatbi-chatbi-server/contracts/openapi.yaml) - RESTful API规范
- [技术研究](specs/002-chatbi-chatbi-server/research.md) - 技术选型研究
- [快速入门](specs/002-chatbi-chatbi-server/quickstart.md) - 详细开发指南
- [任务清单](specs/002-chatbi-chatbi-server/tasks.md) - 实施任务（146个任务）

## 🧪 测试

项目遵循测试驱动开发（TDD）原则：

- **后端测试覆盖率**: 最低80%，核心业务逻辑95%+
- **测试类型**: 单元测试、集成测试、契约测试
- **测试工具**: pytest, pytest-cov, httpx

```bash
# 运行所有测试
pytest

# 查看覆盖率报告
pytest --cov=src --cov-report=html
open htmlcov/index.html
```

## 🎯 核心功能

### 1. 用户认证（P1 - MVP）
- 用户名/密码登录
- JWT令牌认证
- Reader/Admin角色权限

### 2. 自然语言查询（P2 - 核心）
- 自然语言问题输入
- Ollama驱动的NL→SQL转换
- 查询执行和结果展示
- 对话上下文支持

### 3. 数据库连接管理（P3）
- 连接到多个MySQL数据库
- 自动模式发现（表、列、关系）
- 连接测试和验证

### 4. 语义模型管理（P4）
- 创建业务友好的实体和属性
- 定义实体间关系
- 创建计算字段

### 5. 查询历史（P5）
- 查看历史查询
- 搜索和收藏
- 重新执行查询

## 🛡️ 安全性

- ✅ 密码使用bcrypt哈希（成本因子12）
- ✅ 数据库连接密码AES-256加密存储
- ✅ JWT令牌认证（24小时过期）
- ✅ SQL注入防护（只读权限+SQL验证）
- ✅ 基于角色的访问控制
- ✅ 审计日志记录

## 📊 性能目标

- 90%的查询在5秒内返回结果
- 支持50+并发用户
- NL到SQL转换准确率：85%（基础）/ 95%（有语义模型）
- UI响应时间 <200ms (p95)

## 🔧 技术栈

**后端**:
- Python 3.11
- FastAPI 0.104+
- SQLAlchemy 2.0
- Ollama (本地LLM)
- MySQL 8.0+ / Redis 7

**前端**:
- TypeScript 5.x
- React 18
- Vite
- Zustand + TanStack Query
- Tailwind CSS

**基础设施**:
- Docker + Docker Compose
- Alembic (数据库迁移)
- pytest + Vitest (测试)

## 📖 使用示例

### 示例查询

```
用户: 显示总销售额
系统: ✅ 执行查询并显示结果

用户: 按区域分组
系统: ✅ 理解这是跟进问题，展示各区域销售额

用户: 只看华东地区
系统: ✅ 添加筛选条件，展示华东地区销售额
```

### API示例

```bash
# 登录
curl -X POST http://localhost:8000/api/v1/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username": "admin", "password": "admin123"}'

# 执行查询
curl -X POST http://localhost:8000/api/v1/query/execute \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{
    "question": "显示总销售额",
    "database_id": "<database_uuid>"
  }'
```

## 🤝 贡献

本项目遵循[项目宪法](.specify/memory/constitution.md)：

- ✅ 每个函数不超过100行
- ✅ 测试驱动开发（TDD）
- ✅ 最低80%代码覆盖率
- ✅ 中文注释和文档

详见[CONTRIBUTING.md]（待创建）

## 📄 许可证

MIT License

## 🙏 致谢

- [FastAPI](https://fastapi.tiangolo.com/) - 现代化的Python Web框架
- [Ollama](https://ollama.ai/) - 本地语言模型运行时
- [React](https://react.dev/) - 用户界面库

---

**当前状态**: 🚧 开发中

**版本**: 1.0.0-alpha

**最后更新**: 2025-10-15
