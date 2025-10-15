---
description: "ChatBI自然语言转SQL查询系统任务清单"
---

# 任务清单：ChatBI - 自然语言转SQL查询系统

**输入**: 设计文档来自 `/specs/002-chatbi-chatbi-server/`
**前置条件**: plan.md（必需）、spec.md（必需）、data-model.md、contracts/、research.md、quickstart.md

**测试**: 根据宪法要求，所有后端代码必须有单元测试。测试任务包含在每个用户故事中。

**组织**: 任务按用户故事分组，以实现每个故事的独立实施和测试。

## 格式：`[ID] [P?] [Story] 描述`
- **[P]**: 可并行运行（不同文件，无依赖）
- **[Story]**: 任务所属的用户故事（如US1、US2、US3）
- 在描述中包含确切的文件路径

## 路径约定
- **Web应用**: `chatbi-server/src/`, `chatbi-ui/src/`
- 项目从零开始创建完整的ChatBI系统

---

## 第1阶段：设置（项目初始化）

**目的**: 创建项目结构和安装基础依赖

- [x] T001 创建项目根目录结构（chatbi-server/, chatbi-ui/, docker-compose.yml）
- [x] T002 [P] 创建chatbi-server项目结构（src/, tests/, alembic/）
- [x] T003 [P] 创建chatbi-ui项目结构（src/, public/, tests/）
- [x] T004 [P] 初始化chatbi-server Python项目（requirements.txt, requirements-dev.txt, pytest.ini）
- [x] T005 [P] 初始化chatbi-ui Node项目（package.json, tsconfig.json, vite.config.ts）
- [x] T006 创建Docker Compose配置（MySQL, Redis, Ollama服务）
- [x] T007 [P] 创建.env.example环境变量模板
- [x] T008 [P] 创建项目主README.md文档

---

## 第2阶段：基础设施（阻塞性前置条件）

**目的**: 所有用户故事依赖的核心基础设施

**⚠️ 关键**: 在此阶段完成之前，任何用户故事工作都不能开始

### 后端基础设施

- [x] T009 创建FastAPI应用入口在chatbi-server/src/main.py
- [x] T010 [P] 创建配置管理模块在chatbi-server/src/config.py
- [x] T011 [P] 创建数据库连接管理在chatbi-server/src/core/database.py
- [x] T012 [P] 创建安全工具模块（密码哈希、JWT）在chatbi-server/src/core/security.py
- [x] T013 [P] 创建日志配置在chatbi-server/src/core/logging.py
- [x] T014 [P] 创建Ollama客户端封装在chatbi-server/src/core/ollama_client.py
- [x] T015 初始化Alembic数据库迁移在chatbi-server/alembic/
- [x] T016 创建pytest配置和fixtures在chatbi-server/tests/conftest.py

### 前端基础设施

- [x] T017 创建React应用入口在chatbi-ui/src/main.tsx
- [x] T018 [P] 创建根组件在chatbi-ui/src/App.tsx
- [x] T019 [P] 配置Axios API客户端在chatbi-ui/src/services/api.ts
- [x] T020 [P] 创建认证状态store在chatbi-ui/src/stores/authStore.ts
- [x] T021 [P] 创建查询状态store在chatbi-ui/src/stores/queryStore.ts
- [x] T022 [P] 创建通用Layout组件在chatbi-ui/src/components/common/Layout.tsx
- [x] T023 [P] 创建Navigation组件在chatbi-ui/src/components/common/Navigation.tsx
- [x] T024 配置Tailwind CSS在chatbi-ui/tailwind.config.js

**检查点**: 基础设施就绪 - 用户故事实施现在可以并行开始

---

## 第3阶段：用户故事 1 - 用户认证和基于角色的访问（优先级：P1）🎯 MVP

**目标**: 用户可以安全登录ChatBI系统，不同权限级别访问相应功能

**独立测试**: 创建不同角色的用户账户，登录并验证每个角色只能访问其允许的功能

### 用户故事1的测试（根据宪法要求）⚠️

**注意：先写这些测试，确保它们失败后再实施**

- [x] T025 [P] [US1] 后端单元测试：测试User模型在chatbi-server/tests/unit/models/test_user.py
- [x] T026 [P] [US1] 后端单元测试：测试AuthService（密码哈希、JWT生成）在chatbi-server/tests/unit/services/test_auth_service.py
- [x] T027 [P] [US1] 后端单元测试：测试UserService在chatbi-server/tests/unit/services/test_user_service.py
- [x] T028 [P] [US1] 契约测试：验证认证API端点在chatbi-server/tests/contract/test_auth_api.py
- [ ] T029 [P] [US1] 集成测试：测试完整登录流程在chatbi-server/tests/integration/test_auth_flow.py
- [ ] T030 [P] [US1] 前端单元测试：测试LoginForm组件在chatbi-ui/tests/unit/components/auth/LoginForm.test.tsx

### 用户故事1的实施

**后端数据模型**:

- [x] T031 [US1] 创建User数据模型在chatbi-server/src/models/user.py
- [ ] T032 [US1] 创建数据库迁移：用户表在chatbi-server/alembic/versions/

**后端Pydantic模式**:

- [x] T033 [P] [US1] 创建User模式在chatbi-server/src/schemas/user.py
- [x] T034 [P] [US1] 创建Auth模式（LoginRequest, TokenResponse）在chatbi-server/src/schemas/auth.py

**后端服务层**:

- [x] T035 [US1] 实现AuthService（认证逻辑）在chatbi-server/src/services/auth_service.py（依赖T031）
- [x] T036 [US1] 实现UserService（用户管理）在chatbi-server/src/services/user_service.py（依赖T031）

**后端API端点**:

- [x] T037 [US1] 创建API依赖项（认证、数据库会话）在chatbi-server/src/api/deps.py（依赖T035）
- [x] T038 [US1] 实现认证端点（/auth/login, /auth/refresh）在chatbi-server/src/api/auth.py（依赖T035, T037）
- [x] T039 [US1] 实现用户管理端点（CRUD）在chatbi-server/src/api/users.py（依赖T036, T037）
- [x] T040 [US1] 在main.py中注册认证和用户路由在chatbi-server/src/main.py

**前端认证组件**:

- [x] T041 [P] [US1] 创建LoginForm组件在chatbi-ui/src/components/auth/LoginForm.tsx
- [x] T042 [P] [US1] 创建ProtectedRoute组件在chatbi-ui/src/components/auth/ProtectedRoute.tsx
- [x] T043 [P] [US1] 创建认证API服务在chatbi-ui/src/services/authService.ts
- [x] T044 [P] [US1] 创建useAuth自定义Hook在chatbi-ui/src/hooks/useAuth.ts
- [x] T045 [US1] 创建LoginPage在chatbi-ui/src/pages/LoginPage.tsx（依赖T041, T044）
- [x] T046 [US1] 在App.tsx中配置路由和认证保护（依赖T042, T045）

**检查点**: 此时，用户故事1应完全功能且可独立测试 - 用户可以登录并根据角色访问功能

---

## 第4阶段：用户故事 2 - 自然语言数据查询（优先级：P2）

**目标**: Reader用户可以用自然语言提问并获得准确的SQL查询结果

**独立测试**: Reader用户提出各种自然语言问题，验证收到正确的数据结果

### 用户故事2的测试⚠️

- [x] T047 [P] [US2] 后端单元测试：测试QuerySession模型在chatbi-server/tests/unit/models/test_query_session.py
- [x] T048 [P] [US2] 后端单元测试：测试QueryRecord模型在chatbi-server/tests/unit/models/test_query_record.py
- [x] T049 [P] [US2] 后端单元测试：测试NL到语义SQL服务在chatbi-server/tests/unit/services/test_nl_to_semantic_service.py
- [ ] T050 [P] [US2] 后端单元测试：测试语义SQL到SQL服务在chatbi-server/tests/unit/services/test_semantic_to_sql_service.py
- [x] T051 [P] [US2] 后端单元测试：测试查询执行服务在chatbi-server/tests/unit/services/test_query_execution_service.py
- [ ] T052 [P] [US2] 契约测试：验证查询API端点在chatbi-server/tests/contract/test_query_api.py
- [ ] T053 [P] [US2] 集成测试：测试完整查询流程在chatbi-server/tests/integration/test_query_flow.py
- [ ] T054 [P] [US2] 前端单元测试：测试QueryInput组件在chatbi-ui/tests/unit/components/query/QueryInput.test.tsx

### 用户故事2的实施

**后端数据模型**:

- [x] T055 [P] [US2] 创建QuerySession模型在chatbi-server/src/models/query_session.py
- [x] T056 [P] [US2] 创建QueryRecord模型在chatbi-server/src/models/query_record.py
- [ ] T057 [US2] 创建数据库迁移：查询会话和记录表在chatbi-server/alembic/versions/

**后端Pydantic模式**:

- [x] T058 [US2] 创建Query模式在chatbi-server/src/schemas/query.py

**后端服务层**（核心业务逻辑）:

- [x] T059 [US2] 实现NLToSemanticService（自然语言→语义SQL）在chatbi-server/src/services/nl_to_semantic_service.py（依赖T014 Ollama客户端）
- [x] T060 [US2] 实现SemanticToSQLService（语义SQL→可执行SQL）在chatbi-server/src/services/semantic_to_sql_service.py
- [x] T061 [US2] 实现QueryExecutionService（SQL执行）在chatbi-server/src/services/query_execution_service.py（依赖T060）
- [x] T062 [US2] 添加SQL验证器（安全检查）在chatbi-server/src/utils/sql_validator.py

**后端API端点**:

- [x] T063 [US2] 实现查询执行端点（/query/execute）在chatbi-server/src/api/query.py（依赖T059, T061）
- [x] T064 [US2] 实现会话管理端点（/query/sessions）在chatbi-server/src/api/query.py
- [x] T065 [US2] 在main.py中注册查询路由在chatbi-server/src/main.py

**前端查询组件**:

- [x] T066 [P] [US2] 创建QueryInput组件在chatbi-ui/src/components/query/QueryInput.tsx
- [x] T067 [P] [US2] 创建QueryResults组件（表格显示）在chatbi-ui/src/components/query/QueryResults.tsx
- [x] T068 [P] [US2] 创建查询API服务在chatbi-ui/src/services/queryService.ts
- [x] T069 [P] [US2] 创建useQuery自定义Hook在chatbi-ui/src/hooks/useQuery.ts
- [x] T070 [US2] 创建QueryPage在chatbi-ui/src/pages/QueryPage.tsx（依赖T066, T067, T069）
- [x] T071 [US2] 在路由中添加QueryPage（依赖T070）

**检查点**: 此时，用户故事1和2都应独立工作 - 用户可以登录并执行自然语言查询

---

## 第5阶段：用户故事 3 - 数据库连接管理（优先级：P3）

**目标**: Admin用户可以连接ChatBI到数据库并管理这些连接

**独立测试**: Admin添加、测试和删除数据库连接

### 用户故事3的测试⚠️

- [x] T072 [P] [US3] 后端单元测试：测试DatabaseConnection模型在chatbi-server/tests/unit/models/test_database_connection.py
- [x] T073 [P] [US3] 后端单元测试：测试DatabaseService在chatbi-server/tests/unit/services/test_database_service.py
- [x] T074 [P] [US3] 后端单元测试：测试SchemaDiscoveryService在chatbi-server/tests/unit/services/test_schema_discovery_service.py
- [ ] T075 [P] [US3] 契约测试：验证数据库API端点在chatbi-server/tests/contract/test_database_api.py
- [ ] T076 [P] [US3] 集成测试：测试数据库连接流程在chatbi-server/tests/integration/test_database_flow.py
- [ ] T077 [P] [US3] 前端单元测试：测试DatabaseForm组件在chatbi-ui/tests/unit/components/database/DatabaseForm.test.tsx

### 用户故事3的实施

**后端数据模型**:

- [x] T078 [US3] 创建DatabaseConnection模型在chatbi-server/src/models/database_connection.py
- [ ] T079 [US3] 创建数据库迁移：数据库连接表在chatbi-server/alembic/versions/

**后端Pydantic模式**:

- [x] T080 [US3] 创建Database模式在chatbi-server/src/schemas/database.py

**后端服务层**:

- [x] T081 [US3] 实现DatabaseService（连接管理）在chatbi-server/src/services/database_service.py（依赖T078）
- [x] T082 [US3] 实现SchemaDiscoveryService（模式发现）在chatbi-server/src/services/schema_discovery_service.py（依赖T081）

**后端API端点**:

- [x] T083 [US3] 实现数据库连接端点（CRUD）在chatbi-server/src/api/databases.py（依赖T081）
- [x] T084 [US3] 实现模式发现端点（/databases/{id}/schema）在chatbi-server/src/api/databases.py（依赖T082）
- [x] T085 [US3] 实现连接测试端点（/databases/{id}/test）在chatbi-server/src/api/databases.py
- [x] T086 [US3] 在main.py中注册数据库路由在chatbi-server/src/main.py

**前端数据库管理组件**:

- [x] T087 [P] [US3] 创建DatabaseList组件在chatbi-ui/src/components/database/DatabaseList.tsx
- [x] T088 [P] [US3] 创建DatabaseForm组件在chatbi-ui/src/components/database/DatabaseForm.tsx
- [x] T089 [P] [US3] 创建SchemaViewer组件在chatbi-ui/src/components/database/SchemaViewer.tsx
- [x] T090 [P] [US3] 创建数据库API服务在chatbi-ui/src/services/databaseService.ts
- [x] T091 [US3] 创建DatabaseManagementPage在chatbi-ui/src/pages/DatabaseManagementPage.tsx（依赖T087, T088, T089）
- [x] T092 [US3] 在路由中添加DatabaseManagementPage（admin only）（依赖T091）

**检查点**: 此时，用户故事1、2、3都应独立工作 - Admin可以管理数据库连接，Reader可以查询

---

## 第6阶段：用户故事 4 - 语义模型管理（优先级：P4）

**目标**: Admin可以创建和管理语义模型，提高查询准确性

**独立测试**: Admin创建语义模型，Reader使用业务术语查询并获得准确结果

### 用户故事4的测试⚠️

- [ ] T093 [P] [US4] 后端单元测试：测试SemanticEntity模型在chatbi-server/tests/unit/models/test_semantic_entity.py
- [ ] T094 [P] [US4] 后端单元测试：测试SemanticAttribute模型在chatbi-server/tests/unit/models/test_semantic_attribute.py
- [ ] T095 [P] [US4] 后端单元测试：测试SemanticRelationship模型在chatbi-server/tests/unit/models/test_semantic_relationship.py
- [ ] T096 [P] [US4] 后端单元测试：测试SemanticService在chatbi-server/tests/unit/services/test_semantic_service.py
- [ ] T097 [P] [US4] 契约测试：验证语义模型API端点在chatbi-server/tests/contract/test_semantic_api.py
- [ ] T098 [P] [US4] 集成测试：测试语义模型流程在chatbi-server/tests/integration/test_semantic_flow.py
- [ ] T099 [P] [US4] 前端单元测试：测试EntityEditor组件在chatbi-ui/tests/unit/components/semantic/EntityEditor.test.tsx

### 用户故事4的实施

**后端数据模型**:

- [ ] T100 [P] [US4] 创建SemanticEntity模型在chatbi-server/src/models/semantic_entity.py
- [ ] T101 [P] [US4] 创建SemanticAttribute模型在chatbi-server/src/models/semantic_attribute.py
- [ ] T102 [P] [US4] 创建SemanticRelationship模型在chatbi-server/src/models/semantic_relationship.py
- [ ] T103 [US4] 创建数据库迁移：语义模型表在chatbi-server/alembic/versions/

**后端Pydantic模式**:

- [ ] T104 [US4] 创建Semantic模式在chatbi-server/src/schemas/semantic.py

**后端服务层**:

- [ ] T105 [US4] 实现SemanticService（语义模型管理）在chatbi-server/src/services/semantic_service.py（依赖T100-T102）

**后端API端点**:

- [ ] T106 [US4] 实现语义实体端点（CRUD）在chatbi-server/src/api/semantic.py（依赖T105）
- [ ] T107 [US4] 实现语义属性端点在chatbi-server/src/api/semantic.py
- [ ] T108 [US4] 实现语义关系端点在chatbi-server/src/api/semantic.py
- [ ] T109 [US4] 在main.py中注册语义模型路由在chatbi-server/src/main.py

**集成到查询流程**:

- [ ] T110 [US4] 更新NLToSemanticService以使用语义模型在chatbi-server/src/services/nl_to_semantic_service.py

**前端语义模型组件**:

- [ ] T111 [P] [US4] 创建EntityList组件在chatbi-ui/src/components/semantic/EntityList.tsx
- [ ] T112 [P] [US4] 创建EntityEditor组件在chatbi-ui/src/components/semantic/EntityEditor.tsx
- [ ] T113 [P] [US4] 创建RelationshipEditor组件在chatbi-ui/src/components/semantic/RelationshipEditor.tsx
- [ ] T114 [P] [US4] 创建语义模型API服务在chatbi-ui/src/services/semanticService.ts
- [ ] T115 [US4] 创建SemanticModelPage在chatbi-ui/src/pages/SemanticModelPage.tsx（依赖T111-T113）
- [ ] T116 [US4] 在路由中添加SemanticModelPage（admin only）（依赖T115）

**检查点**: 所有四个用户故事现在都应独立工作 - 完整的语义模型功能

---

## 第7阶段：用户故事 5 - 查询历史和管理（优先级：P5）

**目标**: 用户可以查看历史查询、搜索和重用

**独立测试**: 执行多个查询，验证历史记录、搜索和收藏功能

### 用户故事5的测试⚠️

- [ ] T117 [P] [US5] 后端单元测试：测试QueryHistoryService在chatbi-server/tests/unit/services/test_query_history_service.py
- [ ] T118 [P] [US5] 契约测试：验证历史API端点在chatbi-server/tests/contract/test_history_api.py
- [ ] T119 [P] [US5] 前端单元测试：测试QueryHistory组件在chatbi-ui/tests/unit/components/query/QueryHistory.test.tsx

### 用户故事5的实施

**后端服务层**:

- [ ] T120 [US5] 实现QueryHistoryService在chatbi-server/src/services/query_history_service.py

**后端API端点**:

- [ ] T121 [US5] 实现历史记录端点（/history）在chatbi-server/src/api/history.py（依赖T120）
- [ ] T122 [US5] 实现收藏功能端点（/history/{id}/favorite）在chatbi-server/src/api/history.py
- [ ] T123 [US5] 在main.py中注册历史路由在chatbi-server/src/main.py

**前端历史组件**:

- [ ] T124 [P] [US5] 创建QueryHistory组件在chatbi-ui/src/components/query/QueryHistory.tsx
- [ ] T125 [P] [US5] 创建历史API服务在chatbi-ui/src/services/historyService.ts
- [ ] T126 [US5] 创建HistoryPage在chatbi-ui/src/pages/HistoryPage.tsx（依赖T124）
- [ ] T127 [US5] 在路由中添加HistoryPage（依赖T126）
- [ ] T128 [US5] 在QueryPage中集成历史快速访问（依赖T124）

**检查点**: 所有用户故事现在都应独立功能 - 完整的ChatBI系统

---

## 第8阶段：优化与跨领域关注点

**目的**: 影响多个用户故事的改进和最终polish

- [ ] T129 [P] 添加健康检查端点（/health）在chatbi-server/src/api/health.py
- [ ] T130 [P] 配置CORS策略在chatbi-server/src/main.py
- [ ] T131 [P] 添加请求ID追踪中间件在chatbi-server/src/middleware/
- [ ] T132 [P] 添加错误处理中间件在chatbi-server/src/middleware/
- [ ] T133 [P] 创建分页工具在chatbi-server/src/utils/pagination.py
- [ ] T134 代码清理和重构（确保所有函数<100行）
- [ ] T135 性能优化：查询缓存（Redis）
- [ ] T136 性能优化：数据库查询优化（索引）
- [ ] T137 [P] 添加前端错误边界在chatbi-ui/src/components/common/ErrorBoundary.tsx
- [ ] T138 [P] 添加前端加载状态组件在chatbi-ui/src/components/common/LoadingSpinner.tsx
- [ ] T139 前端暗色模式支持
- [ ] T140 前端响应式设计优化（移动设备）
- [ ] T141 [P] 更新项目README.md文档
- [ ] T142 [P] 创建API使用文档
- [ ] T143 [P] 创建部署指南
- [ ] T144 运行完整测试套件并验证覆盖率（后端80%+，核心服务95%+）
- [ ] T145 运行E2E测试验证完整用户流程
- [ ] T146 运行quickstart.md中的验证场景

---

## 依赖关系与执行顺序

### 阶段依赖

- **设置（第1阶段）**: 无依赖 - 可立即开始
- **基础设施（第2阶段）**: 依赖设置完成 - 阻塞所有用户故事
- **用户故事（第3-7阶段）**: 所有依赖基础设施阶段完成
  - 用户故事可以并行进行（如果有足够人员）
  - 或按优先级顺序（P1 → P2 → P3 → P4 → P5）
- **优化（最终阶段）**: 依赖所有期望的用户故事完成

### 用户故事依赖

- **用户故事 1（P1）**: 可在基础设施（第2阶段）后开始 - 不依赖其他故事
- **用户故事 2（P2）**: 依赖US1（需要认证），但查询逻辑独立
- **用户故事 3（P3）**: 可在基础设施（第2阶段）后开始 - 不依赖US1或US2，但实际使用需要US1认证
- **用户故事 4（P4）**: 依赖US3（需要数据库连接）和US2（增强查询），但可独立测试
- **用户故事 5（P5）**: 依赖US2（需要查询记录），但可独立测试

**实际执行建议**: 按P1→P2→P3→P4→P5顺序执行，因为后续故事通常增强前面的功能

### 每个用户故事内部

- 测试必须先写并失败后再实施（TDD）
- 数据模型在服务之前
- 服务在端点之前
- 后端在前端集成之前（或并行开发）
- 故事完成后再转到下一个优先级

### 并行机会

- 所有标记为[P]的设置任务可并行运行
- 所有标记为[P]的基础设施任务可并行运行（在第2阶段内）
- 一旦基础设施阶段完成，理论上所有用户故事可并行开始（但有依赖关系，建议顺序执行）
- 用户故事内标记为[P]的测试可并行运行
- 用户故事内标记为[P]的模型可并行运行
- 前后端可由不同团队成员并行工作

---

## 用户故事1的并行示例

```bash
# 同时启动用户故事1的所有测试（TDD）:
任务: "后端单元测试：测试User模型在chatbi-server/tests/unit/models/test_user.py"
任务: "后端单元测试：测试AuthService在chatbi-server/tests/unit/services/test_auth_service.py"
任务: "后端单元测试：测试UserService在chatbi-server/tests/unit/services/test_user_service.py"
任务: "契约测试：验证认证API端点在chatbi-server/tests/contract/test_auth_api.py"
任务: "集成测试：测试完整登录流程在chatbi-server/tests/integration/test_auth_flow.py"
任务: "前端单元测试：测试LoginForm组件在chatbi-ui/tests/unit/components/auth/LoginForm.test.tsx"

# 同时启动用户故事1的Pydantic模式:
任务: "创建User模式在chatbi-server/src/schemas/user.py"
任务: "创建Auth模式在chatbi-server/src/schemas/auth.py"

# 同时启动用户故事1的前端组件:
任务: "创建LoginForm组件在chatbi-ui/src/components/auth/LoginForm.tsx"
任务: "创建ProtectedRoute组件在chatbi-ui/src/components/auth/ProtectedRoute.tsx"
任务: "创建认证API服务在chatbi-ui/src/services/authService.ts"
任务: "创建useAuth自定义Hook在chatbi-ui/src/hooks/useAuth.ts"
```

---

## 实施策略

### MVP优先（用户故事1）

1. 完成第1阶段：设置
2. 完成第2阶段：基础设施（关键 - 阻塞所有故事）
3. 完成第3阶段：用户故事1（认证）
4. **停止并验证**: 独立测试用户故事1
5. 如果准备好就部署/演示

### 增量交付

1. 完成设置 + 基础设施 → 基础就绪
2. 添加用户故事1 → 独立测试 → 部署/演示（MVP！）
3. 添加用户故事2 → 独立测试 → 部署/演示（核心功能）
4. 添加用户故事3 → 独立测试 → 部署/演示
5. 添加用户故事4 → 独立测试 → 部署/演示
6. 添加用户故事5 → 独立测试 → 部署/演示
7. 每个故事都在不破坏先前故事的情况下增加价值

### 并行团队策略

有多个开发人员时：

1. 团队一起完成设置 + 基础设施
2. 一旦基础设施完成：
   - 后端开发人员：按顺序实施US1→US2→US3→US4→US5
   - 前端开发人员：并行开发各用户故事的UI组件
   - 两者通过API契约协调
3. 定期集成和测试

---

## 说明

- [P]任务 = 不同文件，无依赖
- [Story]标签将任务映射到特定用户故事以便追溯
- 每个用户故事应可独立完成和测试
- 在实施前验证测试失败（TDD）
- 在每个任务或逻辑组后提交
- 在任何检查点停止以独立验证故事
- 避免：模糊任务、相同文件冲突、破坏独立性的跨故事依赖

---

## 任务统计摘要

**总任务数**: 146
**测试任务数**: 30（根据宪法要求）
**并行机会**: 58个任务标记为[P]

**每个用户故事的任务数**:
- 设置阶段: 8个任务
- 基础设施阶段: 16个任务
- 用户故事1（P1 - 认证）: 22个任务（6个测试 + 16个实施）
- 用户故事2（P2 - 查询）: 25个任务（8个测试 + 17个实施）
- 用户故事3（P3 - 数据库）: 21个任务（6个测试 + 15个实施）
- 用户故事4（P4 - 语义模型）: 24个任务（7个测试 + 17个实施）
- 用户故事5（P5 - 历史）: 12个任务（3个测试 + 9个实施）
- 优化阶段: 18个任务

**建议的MVP范围**: 
- 第1阶段（设置）+ 第2阶段（基础设施）+ 第3阶段（用户故事1）
- 总计：46个任务
- 预计完成时间：5-7个工作日（单人）或2-3天（团队）

**核心功能范围**（MVP + 查询）:
- 前3阶段 + 第4阶段（用户故事2）
- 总计：71个任务
- 这提供了基本的认证和查询功能

**覆盖率目标**:
- 后端核心服务（查询处理、语义转换）：95%+
- 后端整体：80%+
- 前端组件：70%+

**独立测试标准**（每个用户故事）:
- ✅ US1: 创建用户账户 → 登录 → 验证角色权限
- ✅ US2: Reader登录 → 提出自然语言问题 → 收到结果
- ✅ US3: Admin登录 → 添加数据库连接 → 查看模式
- ✅ US4: Admin创建语义模型 → Reader用业务术语查询
- ✅ US5: 执行查询 → 查看历史 → 搜索和收藏

所有任务遵循严格的检查清单格式，包含任务ID、并行标记、用户故事标签和确切的文件路径。准备好开始实施！🚀

