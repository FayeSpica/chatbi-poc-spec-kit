# 实施计划：ChatBI - 自然语言转SQL查询系统

**分支**: `002-chatbi-chatbi-server` | **日期**: 2025-10-15 | **规格**: [spec.md](spec.md)
**输入**: 功能规格来自 `/specs/002-chatbi-chatbi-server/spec.md`

**说明**: 本模板由 `/speckit.plan` 命令填写。查看 `.specify/templates/commands/plan.md` 了解执行工作流程。

## 摘要

ChatBI是一个自然语言数据查询系统，使非技术用户能够使用自然语言提问来查询MySQL数据库，无需了解SQL语法。系统采用三层处理架构：自然语言 → 语义SQL → 可执行SQL。包含基于角色的访问控制（读者/管理员）、语义模型管理功能和对话上下文支持。技术栈采用Python后端（FastAPI）+ TypeScript前端（React）+ 本地Ollama语言模型 + MySQL数据库。

## 技术上下文

**语言/版本**: Python 3.11 (后端), TypeScript 5.x / Node.js 20.x (前端)  
**主要依赖**: 
- 后端: FastAPI 0.104+, SQLAlchemy 2.0+, Pydantic 2.0+, python-ollama, PyMySQL
- 前端: React 18+, TypeScript 5+, TanStack Query, Zustand, Tailwind CSS
- 基础设施: Docker Compose, Ollama (本地), MySQL 8.0+

**存储**: MySQL 8.0+ (业务数据 + 语义模型元数据)  
**测试**: 
- 后端: pytest, pytest-cov (覆盖率), pytest-asyncio, httpx (API测试)
- 前端: Vitest, React Testing Library, Playwright (E2E)

**目标平台**: Web应用 (浏览器: Chrome/Firefox/Safari, 服务器: Linux/Docker)  
**项目类型**: Web应用 (chatbi-server后端 + chatbi-ui前端)  
**性能目标**: 
- 90%的查询在5秒内返回结果
- 支持50+并发用户
- 自然语言到SQL转换准确率85%（无语义模型）/ 95%（有语义模型）
- UI响应时间 <200ms (p95)

**约束**: 
- 仅支持只读查询（禁止INSERT/UPDATE/DELETE）
- 查询结果集限制为10,000行
- 单个查询超时时间30秒
- 语义模型变更需要管理员权限
- 必须支持多数据库连接
- 所有敏感数据加密存储

**规模/范围**: 
- 初始目标: 50个并发用户
- 支持多个数据库连接（每个可达100+表）
- 每个用户会话可维护10轮对话上下文
- 语义模型支持200+实体定义

## 宪法检查

*门禁：必须在第0阶段研究之前通过。在第1阶段设计后重新检查。*

### ✅ I. 函数大小规范
- **要求**: 后端每个函数不超过100行
- **状态**: ✅ 合规
- **实施**: 通过服务层模式、辅助函数提取、单一职责原则确保小函数

### ✅ II. 测试驱动开发（不可协商）
- **要求**: 所有后端代码必须有单元测试，先写测试
- **状态**: ✅ 合规
- **实施**: 采用TDD流程（红-绿-重构），pytest框架，Phase 2任务将包含测试任务

### ✅ III. 代码覆盖率标准
- **要求**: 最低80%行覆盖率，关键业务逻辑95%+
- **状态**: ✅ 合规
- **实施**: pytest-cov自动生成报告，CI/CD管道强制执行，关键模块（查询处理、语义转换）要求95%+

### ✅ IV. 后端最佳实践
- **要求**: 关注点分离、依赖注入、错误处理、输入验证、结构化日志
- **状态**: ✅ 合规
- **实施**: 
  - 分层架构: models (数据模型) / services (业务逻辑) / api (路由)
  - FastAPI依赖注入用于数据库会话、认证
  - Pydantic模式用于API边界验证
  - 结构化日志（JSON格式）带请求ID追踪

### ✅ V. 可维护性与文档
- **要求**: 公共API文档化、复杂算法注释、README、中文注释
- **状态**: ✅ 合规
- **实施**: 
  - OpenAPI自动生成API文档
  - 每个服务模块包含README
  - 复杂业务逻辑（语义SQL转换）包含中文解释注释
  - 快速入门指南（quickstart.md）

### ✅ VI. 中文语言沟通
- **要求**: 规格、计划、文档使用中文，代码注释中文，用户界面中文
- **状态**: ✅ 合规
- **实施**: 
  - 所有文档使用中文
  - UI界面元素、错误消息使用中文
  - 代码注释使用中文
  - 技术标识符（变量名、函数名）使用英文（行业标准）

**门禁结果**: ✅ 通过 - 所有宪法原则已考虑并纳入设计

## 项目结构

### 文档（本功能）

```
specs/002-chatbi-chatbi-server/
├── plan.md              # 本文件 (/speckit.plan 命令输出)
├── research.md          # 第0阶段输出 (/speckit.plan 命令)
├── data-model.md        # 第1阶段输出 (/speckit.plan 命令)
├── quickstart.md        # 第1阶段输出 (/speckit.plan 命令)
├── contracts/           # 第1阶段输出 (/speckit.plan 命令)
│   ├── openapi.yaml     # 后端API规范
│   └── README.md        # 契约说明文档
├── checklists/          # 质量检查清单
│   └── requirements.md  # 需求质量检查清单
└── tasks.md             # 第2阶段输出 (/speckit.tasks 命令 - 不由 /speckit.plan 创建)
```

### 源代码（仓库根目录）

```
chatbi-poc-spec-kit/
├── docker-compose.yml           # Docker编排配置
├── .env.example                 # 环境变量模板
├── README.md                    # 项目主文档
│
├── chatbi-server/               # 后端服务
│   ├── src/
│   │   ├── __init__.py
│   │   ├── main.py              # FastAPI应用入口
│   │   ├── config.py            # 配置管理
│   │   │
│   │   ├── models/              # 数据模型（SQLAlchemy ORM）
│   │   │   ├── __init__.py
│   │   │   ├── user.py          # 用户模型
│   │   │   ├── database_connection.py  # 数据库连接模型
│   │   │   ├── semantic_entity.py      # 语义实体模型
│   │   │   ├── semantic_attribute.py   # 语义属性模型
│   │   │   ├── semantic_relationship.py # 语义关系模型
│   │   │   ├── query_session.py        # 查询会话模型
│   │   │   └── query_record.py         # 查询记录模型
│   │   │
│   │   ├── schemas/             # Pydantic模式（API请求/响应）
│   │   │   ├── __init__.py
│   │   │   ├── user.py          # 用户模式
│   │   │   ├── auth.py          # 认证模式
│   │   │   ├── database.py      # 数据库模式
│   │   │   ├── semantic.py      # 语义模型模式
│   │   │   └── query.py         # 查询模式
│   │   │
│   │   ├── services/            # 业务逻辑服务
│   │   │   ├── __init__.py
│   │   │   ├── auth_service.py  # 认证服务
│   │   │   ├── user_service.py  # 用户管理服务
│   │   │   ├── database_service.py  # 数据库连接服务
│   │   │   ├── schema_discovery_service.py  # 模式发现服务
│   │   │   ├── semantic_service.py          # 语义模型服务
│   │   │   ├── nl_to_semantic_service.py    # 自然语言→语义SQL服务
│   │   │   ├── semantic_to_sql_service.py   # 语义SQL→SQL服务
│   │   │   ├── query_execution_service.py   # 查询执行服务
│   │   │   └── query_history_service.py     # 查询历史服务
│   │   │
│   │   ├── api/                 # API路由
│   │   │   ├── __init__.py
│   │   │   ├── deps.py          # 依赖项（认证、数据库会话）
│   │   │   ├── auth.py          # 认证端点
│   │   │   ├── users.py         # 用户管理端点
│   │   │   ├── databases.py     # 数据库连接端点
│   │   │   ├── semantic.py      # 语义模型端点
│   │   │   ├── query.py         # 查询端点
│   │   │   └── history.py       # 历史记录端点
│   │   │
│   │   ├── core/                # 核心工具
│   │   │   ├── __init__.py
│   │   │   ├── security.py      # 密码哈希、JWT
│   │   │   ├── database.py      # 数据库连接管理
│   │   │   ├── logging.py       # 结构化日志配置
│   │   │   └── ollama_client.py # Ollama客户端封装
│   │   │
│   │   └── utils/               # 工具函数
│   │       ├── __init__.py
│   │       ├── sql_validator.py # SQL安全验证
│   │       └── pagination.py    # 分页工具
│   │
│   ├── tests/                   # 测试
│   │   ├── __init__.py
│   │   ├── conftest.py          # pytest配置和fixtures
│   │   ├── contract/            # 契约测试（API契约）
│   │   │   ├── test_auth_api.py
│   │   │   ├── test_query_api.py
│   │   │   └── test_semantic_api.py
│   │   ├── integration/         # 集成测试（端到端流程）
│   │   │   ├── test_query_flow.py
│   │   │   ├── test_semantic_flow.py
│   │   │   └── test_database_flow.py
│   │   └── unit/                # 单元测试（服务、工具）
│   │       ├── services/
│   │       │   ├── test_auth_service.py
│   │       │   ├── test_nl_to_semantic_service.py
│   │       │   └── test_query_execution_service.py
│   │       └── utils/
│   │           └── test_sql_validator.py
│   │
│   ├── alembic/                 # 数据库迁移
│   │   ├── versions/
│   │   └── env.py
│   ├── alembic.ini              # Alembic配置
│   ├── requirements.txt         # Python依赖
│   ├── requirements-dev.txt     # 开发依赖
│   ├── Dockerfile               # Docker镜像
│   ├── pytest.ini               # pytest配置
│   └── README.md                # 后端文档
│
├── chatbi-ui/                   # 前端应用
│   ├── public/
│   │   └── index.html
│   ├── src/
│   │   ├── main.tsx             # 应用入口
│   │   ├── App.tsx              # 根组件
│   │   │
│   │   ├── components/          # UI组件
│   │   │   ├── auth/
│   │   │   │   ├── LoginForm.tsx
│   │   │   │   └── ProtectedRoute.tsx
│   │   │   ├── query/
│   │   │   │   ├── QueryInput.tsx
│   │   │   │   ├── QueryResults.tsx
│   │   │   │   └── QueryHistory.tsx
│   │   │   ├── semantic/
│   │   │   │   ├── EntityList.tsx
│   │   │   │   ├── EntityEditor.tsx
│   │   │   │   └── RelationshipEditor.tsx
│   │   │   ├── database/
│   │   │   │   ├── DatabaseList.tsx
│   │   │   │   ├── DatabaseForm.tsx
│   │   │   │   └── SchemaViewer.tsx
│   │   │   └── common/
│   │   │       ├── Layout.tsx
│   │   │       ├── Navigation.tsx
│   │   │       └── LoadingSpinner.tsx
│   │   │
│   │   ├── pages/               # 页面组件
│   │   │   ├── LoginPage.tsx
│   │   │   ├── QueryPage.tsx
│   │   │   ├── SemanticModelPage.tsx
│   │   │   ├── DatabaseManagementPage.tsx
│   │   │   └── HistoryPage.tsx
│   │   │
│   │   ├── services/            # API客户端
│   │   │   ├── api.ts           # Axios实例配置
│   │   │   ├── authService.ts
│   │   │   ├── queryService.ts
│   │   │   ├── semanticService.ts
│   │   │   └── databaseService.ts
│   │   │
│   │   ├── stores/              # 状态管理（Zustand）
│   │   │   ├── authStore.ts
│   │   │   ├── queryStore.ts
│   │   │   └── uiStore.ts
│   │   │
│   │   ├── hooks/               # 自定义Hooks
│   │   │   ├── useAuth.ts
│   │   │   ├── useQuery.ts
│   │   │   └── useSemantic.ts
│   │   │
│   │   ├── types/               # TypeScript类型定义
│   │   │   ├── user.ts
│   │   │   ├── query.ts
│   │   │   ├── semantic.ts
│   │   │   └── database.ts
│   │   │
│   │   └── utils/               # 工具函数
│   │       ├── formatters.ts
│   │       └── validators.ts
│   │
│   ├── tests/                   # 前端测试
│   │   ├── unit/
│   │   │   └── components/
│   │   └── e2e/
│   │       └── query-flow.spec.ts
│   │
│   ├── package.json
│   ├── tsconfig.json
│   ├── vite.config.ts
│   ├── tailwind.config.js
│   ├── Dockerfile
│   └── README.md                # 前端文档
│
└── .specify/                    # 规格工具配置（保持不变）
```

**结构决策**: 选择Web应用结构（选项2），因为项目明确包含chatbi-server（后端）和chatbi-ui（前端）两个独立服务。后端采用FastAPI分层架构（models/services/api），前端采用React组件化架构（components/pages/services）。两者通过RESTful API通信，使用Docker Compose编排。

## 复杂度追踪

本项目遵守所有宪法原则，无需记录违规。

| 潜在关注点 | 为何需要 | 对齐方式 |
|-----------|---------|---------|
| 三层查询处理 (NL→语义SQL→SQL) | 提供语义抽象层，提高准确性 | 每层独立服务类，单一职责，<100行函数 |
| 多数据库连接支持 | 业务需求：连接多个MySQL实例 | 连接池模式，每个连接独立配置对象 |
| 对话上下文维护 | 支持跟进问题，改善UX | 会话存储服务，简单键值缓存 |
