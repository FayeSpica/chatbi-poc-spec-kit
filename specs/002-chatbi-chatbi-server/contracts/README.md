# ChatBI API 契约

本目录包含ChatBI系统的API契约定义。

## 文件说明

### openapi.yaml

OpenAPI 3.0规范，定义了所有RESTful API端点、请求/响应模式和认证方式。

**用途**:
- 后端开发参考：FastAPI自动生成文档和验证
- 前端开发参考：生成TypeScript类型定义和API客户端
- 测试参考：契约测试验证API符合规范
- 文档生成：使用Swagger UI或Redoc展示交互式文档

## API端点总览

### 认证 (`/auth`)
- `POST /auth/login` - 用户登录
- `POST /auth/refresh` - 刷新访问令牌

### 用户管理 (`/users`)
- `GET /users/me` - 获取当前用户信息
- `GET /users` - 列出所有用户 (admin)
- `POST /users` - 创建用户 (admin)
- `GET /users/{user_id}` - 获取用户详情 (admin)
- `PUT /users/{user_id}` - 更新用户 (admin)

### 数据库连接 (`/databases`)
- `GET /databases` - 列出数据库连接
- `POST /databases` - 创建连接 (admin)
- `GET /databases/{database_id}` - 获取连接详情
- `DELETE /databases/{database_id}` - 删除连接 (admin)
- `GET /databases/{database_id}/schema` - 获取数据库模式
- `POST /databases/{database_id}/schema` - 刷新模式 (admin)
- `POST /databases/{database_id}/test` - 测试连接

### 语义模型 (`/semantic`)
- `GET /semantic/entities` - 列出语义实体
- `POST /semantic/entities` - 创建实体 (admin)
- `GET /semantic/entities/{entity_id}` - 获取实体详情
- `PUT /semantic/entities/{entity_id}` - 更新实体 (admin)
- `DELETE /semantic/entities/{entity_id}` - 删除实体 (admin)
- `POST /semantic/entities/{entity_id}/attributes` - 创建属性 (admin)
- `POST /semantic/relationships` - 创建关系 (admin)

### 查询执行 (`/query`)
- `POST /query/execute` - 执行自然语言查询
- `POST /query/sessions` - 创建查询会话
- `GET /query/sessions/{session_id}` - 获取会话详情

### 查询历史 (`/history`)
- `GET /history` - 获取查询历史
- `POST /history/{record_id}/favorite` - 收藏查询

## 认证方式

所有端点（除`/auth/login`）都需要Bearer Token认证：

```http
Authorization: Bearer <access_token>
```

JWT令牌包含：
- `sub`: 用户ID
- `role`: 用户角色 (reader/admin)
- `exp`: 过期时间

## 权限模型

### Reader（读者）
- ✅ 执行查询
- ✅ 查看查询历史
- ✅ 查看数据库连接和模式
- ✅ 查看语义实体
- ❌ 创建/修改数据库连接
- ❌ 创建/修改语义模型

### Admin（管理员）
- ✅ 所有Reader权限
- ✅ 创建/修改/删除用户
- ✅ 创建/修改/删除数据库连接
- ✅ 创建/修改/删除语义模型
- ✅ 查看所有用户的查询历史

## 使用示例

### 1. 登录获取令牌

```bash
curl -X POST http://localhost:8000/api/v1/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "username": "admin",
    "password": "password123"
  }'
```

响应：
```json
{
  "access_token": "eyJhbGc...",
  "refresh_token": "eyJhbGc...",
  "token_type": "bearer",
  "expires_in": 86400
}
```

### 2. 执行自然语言查询

```bash
curl -X POST http://localhost:8000/api/v1/query/execute \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <access_token>" \
  -d '{
    "question": "显示总销售额",
    "database_id": "db-uuid-123"
  }'
```

响应：
```json
{
  "query_id": "query-uuid-456",
  "semantic_query": {
    "entities": ["销售记录"],
    "aggregations": [
      {"function": "SUM", "attribute": "销售额", "alias": "总销售额"}
    ]
  },
  "generated_sql": "SELECT SUM(amount) AS 总销售额 FROM sales",
  "results": [
    {"总销售额": 1234567.89}
  ],
  "result_count": 1,
  "execution_time_ms": 234,
  "explanation": "计算所有销售记录的总销售额"
}
```

### 3. 创建语义实体（Admin）

```bash
curl -X POST http://localhost:8000/api/v1/semantic/entities \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <admin_token>" \
  -d '{
    "database_connection_id": "db-uuid-123",
    "name": "sales_records",
    "display_name": "销售记录",
    "description": "所有销售交易记录",
    "source_table": "sales",
    "synonyms": ["销售", "订单", "交易"]
  }'
```

## 生成代码工具

### 前端TypeScript类型

```bash
# 使用openapi-typescript生成类型
npx openapi-typescript openapi.yaml -o ./src/types/api.ts
```

### API客户端

```bash
# 使用openapi-generator-cli生成TypeScript Axios客户端
npx @openapitools/openapi-generator-cli generate \
  -i openapi.yaml \
  -g typescript-axios \
  -o ./src/api-client
```

## 测试

### 契约测试

使用`schemathesis`或`dredd`验证API实现符合契约：

```bash
# 使用schemathesis测试
pip install schemathesis
schemathesis run openapi.yaml --base-url http://localhost:8000/api/v1
```

### 交互式文档

FastAPI自动提供Swagger UI和Redoc：

- Swagger UI: http://localhost:8000/docs
- Redoc: http://localhost:8000/redoc

## 版本控制

API版本通过URL路径控制：`/api/v1/...`

**版本策略**:
- v1: 初始版本
- 向后兼容的变更在同一版本内
- 破坏性变更创建新版本（v2, v3...）
- 旧版本保留至少6个月后废弃

## 错误码

| HTTP状态码 | 说明 |
|-----------|------|
| 200 | 成功 |
| 201 | 创建成功 |
| 204 | 删除成功（无内容） |
| 400 | 请求参数错误 |
| 401 | 未认证 |
| 403 | 权限不足 |
| 404 | 资源不存在 |
| 408 | 请求超时 |
| 409 | 冲突（如删除有依赖的资源） |
| 500 | 服务器内部错误 |

错误响应格式：
```json
{
  "error": "ValidationError",
  "message": "用户名已存在",
  "details": {
    "field": "username",
    "value": "admin"
  }
}
```

## 更新日志

### v1.0.0 (2025-10-15)
- 初始API设计
- 所有核心功能端点
- JWT认证
- RBAC权限模型

