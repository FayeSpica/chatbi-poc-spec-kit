# 技术研究：ChatBI项目

**日期**: 2025-10-15  
**目的**: 为ChatBI自然语言转SQL系统的技术选型和架构决策提供研究支持

## 研究主题

### 1. 自然语言到SQL转换方案

#### 决策：使用Ollama本地大语言模型 + 提示工程

**选择理由**:
- 本地部署，无需外部API调用，降低延迟和成本
- 数据隐私保护：敏感的数据库模式不会发送到云端
- Ollama支持多种开源模型（Llama 2, CodeLlama, Mistral等）
- 通过提示模板和few-shot示例可实现较高准确率

**实施方案**:
1. 使用提示模板结构化请求，包含：
   - 数据库模式信息（表、列、关系）
   - 语义模型映射（如果存在）
   - 用户问题
   - Few-shot示例（典型问题-SQL对）
2. 采用思维链（Chain-of-Thought）提示引导模型推理
3. 返回结构化JSON响应（包含SQL、解释、置信度）

**备选方案**:
- OpenAI API（成本高，隐私问题）
- 预训练Text-to-SQL模型（准确率可能较低，需要微调）
- 基于规则的NLU引擎（维护成本高，扩展性差）

**性能预期**:
- 基础准确率（无语义模型）: 75-85%
- 增强准确率（有语义模型）: 90-95%
- 平均响应时间: 2-4秒（取决于模型大小和硬件）

---

### 2. 语义SQL中间层设计

#### 决策：使用YAML/JSON语义查询DSL

**选择理由**:
- 与具体数据库无关的抽象层
- 易于解析和转换
- 支持业务术语到技术字段的映射
- 可验证和优化

**语义SQL格式示例**:
```yaml
semantic_query:
  entities:
    - name: "销售记录"
      alias: "sales"
  attributes:
    - "区域"
    - "总销售额"
  aggregations:
    - function: "SUM"
      attribute: "销售额"
      alias: "总销售额"
  filters:
    - attribute: "日期"
      operator: ">="
      value: "2024-01-01"
  group_by:
    - "区域"
```

**转换流程**:
1. 自然语言 → Ollama → 语义查询DSL
2. 语义查询DSL + 语义模型映射 → SQL生成器 → 具体SQL
3. 执行SQL → 结果集 → 格式化响应

**优势**:
- 解耦自然语言理解和SQL生成
- 语义层可独立测试和优化
- 支持多种数据库方言（未来扩展）
- 便于查询审计和日志记录

---

### 3. 认证与授权方案

#### 决策：JWT + 基于角色的访问控制（RBAC）

**选择理由**:
- JWT无状态，易于横向扩展
- FastAPI原生支持JWT认证
- RBAC两角色模型简单直观（reader/admin）
- 成熟的安全模式

**实施细节**:
```python
# 角色枚举
class UserRole(str, Enum):
    READER = "reader"  # 只能查询
    ADMIN = "admin"    # 查询 + 管理

# JWT payload
{
    "sub": "user_id",
    "role": "admin",
    "exp": 1234567890
}

# 权限装饰器
@require_role(UserRole.ADMIN)
async def create_semantic_entity(...):
    pass
```

**安全措施**:
- 密码使用bcrypt哈希（成本因子12）
- JWT过期时间：24小时
- Refresh token机制（7天有效期）
- 所有敏感操作记录审计日志

**备选方案**:
- OAuth2 + 外部身份提供商（过于复杂，不适合POC）
- Session-based认证（需要会话存储，扩展性差）

---

### 4. 数据库模式发现

#### 决策：使用SQLAlchemy反射 + Information Schema查询

**选择理由**:
- SQLAlchemy提供跨数据库的反射API
- Information Schema是SQL标准，获取元数据可靠
- 可提取表、列、类型、主键、外键等信息

**发现流程**:
```python
# 1. 使用SQLAlchemy反射获取所有表
metadata = MetaData()
metadata.reflect(bind=engine)

# 2. 查询Information Schema获取详细信息
查询: INFORMATION_SCHEMA.COLUMNS
查询: INFORMATION_SCHEMA.KEY_COLUMN_USAGE
查询: INFORMATION_SCHEMA.REFERENTIAL_CONSTRAINTS

# 3. 构建模式图谱
{
    "tables": [
        {
            "name": "orders",
            "columns": [
                {"name": "id", "type": "INT", "primary_key": true},
                {"name": "customer_id", "type": "INT", "foreign_key": "customers.id"}
            ]
        }
    ],
    "relationships": [
        {"from": "orders.customer_id", "to": "customers.id", "type": "many-to-one"}
    ]
}
```

**挑战与解决方案**:
- 大型数据库（100+表）: 异步发现 + 缓存
- 权限问题：连接用户需要INFORMATION_SCHEMA读权限
- 性能：首次发现慢，后续增量更新

---

### 5. 查询执行安全

#### 决策：只读权限 + SQL解析验证 + 参数化查询

**选择理由**:
- 防止数据修改和删除
- 防止SQL注入攻击
- 限制资源消耗

**安全层级**:
1. **数据库层**：使用只读用户连接（GRANT SELECT）
2. **应用层**：SQL语句解析检查（禁止DML/DDL）
3. **执行层**：使用参数化查询（SQLAlchemy）

**SQL验证器**:
```python
def validate_sql_safety(sql: str) -> bool:
    # 1. 解析SQL（使用sqlparse库）
    parsed = sqlparse.parse(sql)[0]
    
    # 2. 检查语句类型
    if parsed.get_type() != 'SELECT':
        raise ForbiddenOperationError("只允许SELECT查询")
    
    # 3. 检查危险关键字
    dangerous_keywords = ['DROP', 'DELETE', 'UPDATE', 'INSERT', 
                          'ALTER', 'CREATE', 'TRUNCATE']
    if any(kw in sql.upper() for kw in dangerous_keywords):
        raise ForbiddenOperationError("检测到不允许的SQL操作")
    
    # 4. 检查注释（可能隐藏恶意代码）
    if '--' in sql or '/*' in sql:
        raise SuspiciousQueryError("SQL注释被禁止")
    
    return True
```

**资源限制**:
- 查询超时：30秒
- 结果集限制：10,000行（分页）
- 并发限制：每用户最多5个活跃查询

---

### 6. 对话上下文管理

#### 决策：Redis会话存储 + 滑动窗口上下文

**选择理由**:
- Redis高性能键值存储，支持过期
- 简单的会话模型，无需复杂状态机
- 滑动窗口保持最近N轮对话

**上下文结构**:
```python
# Redis键: session:{user_id}:{session_id}
{
    "session_id": "abc123",
    "user_id": "user456",
    "database_id": "db789",
    "conversation_history": [
        {
            "turn": 1,
            "user_question": "显示总销售额",
            "semantic_query": {...},
            "sql": "SELECT SUM(amount) FROM sales",
            "timestamp": "2025-10-15T10:00:00Z"
        },
        {
            "turn": 2,
            "user_question": "按区域分组",  # 跟进问题
            "context_reference": 1,  # 引用前一轮
            "semantic_query": {...},
            "sql": "SELECT region, SUM(amount) FROM sales GROUP BY region",
            "timestamp": "2025-10-15T10:01:30Z"
        }
    ],
    "created_at": "2025-10-15T10:00:00Z",
    "expires_at": "2025-10-15T12:00:00Z"  # 2小时过期
}
```

**上下文策略**:
- 保留最近10轮对话
- 会话空闲2小时后过期
- 跟进问题携带前文信息到Ollama提示

**备选方案**:
- 数据库存储（性能较差，适合长期历史）
- 内存存储（无法横向扩展）

---

### 7. 前端状态管理

#### 决策：Zustand + TanStack Query (React Query)

**选择理由**:
- Zustand轻量级（<1KB），简单API
- TanStack Query专门处理服务器状态（缓存、重新获取、乐观更新）
- 两者配合：Zustand管理UI状态，TanStack Query管理服务器状态

**状态架构**:
```typescript
// Zustand - UI状态
interface AuthStore {
    user: User | null;
    token: string | null;
    login: (credentials) => Promise<void>;
    logout: () => void;
}

// TanStack Query - 服务器状态
const { data: queryResult, isLoading } = useQuery({
    queryKey: ['query', sessionId],
    queryFn: () => queryService.executeQuery(question),
    staleTime: 5 * 60 * 1000,  // 5分钟内不重新获取
});
```

**优势**:
- 自动缓存和重新验证
- 乐观更新（用户体验佳）
- 错误处理和重试机制
- DevTools支持调试

**备选方案**:
- Redux（过于复杂，样板代码多）
- MobX（学习曲线陡峭）
- Context API（性能问题，缺少缓存）

---

### 8. API设计模式

#### 决策：RESTful API + OpenAPI 3.0规范

**选择理由**:
- REST是Web API标准，易于理解和使用
- FastAPI自动生成OpenAPI文档
- 支持自动客户端生成（TypeScript）

**端点设计**:
```
POST   /api/v1/auth/login              # 登录
POST   /api/v1/auth/refresh            # 刷新token
GET    /api/v1/users/me                # 获取当前用户
POST   /api/v1/users                   # 创建用户（admin）

GET    /api/v1/databases               # 列出数据库连接
POST   /api/v1/databases               # 创建连接（admin）
GET    /api/v1/databases/{id}/schema   # 获取模式

GET    /api/v1/semantic/entities       # 列出语义实体
POST   /api/v1/semantic/entities       # 创建实体（admin）
PUT    /api/v1/semantic/entities/{id}  # 更新实体（admin）

POST   /api/v1/query/execute           # 执行查询
GET    /api/v1/query/sessions/{id}     # 获取会话
GET    /api/v1/query/history           # 查询历史
```

**版本策略**:
- URL路径版本控制（/api/v1）
- 向后兼容原则
- 废弃端点保留至少一个版本

---

### 9. 测试策略

#### 决策：三层测试金字塔（单元 > 集成 > E2E）

**测试比例**:
- 单元测试：70%（快速、隔离、大量）
- 集成测试：20%（端到端流程）
- 契约测试：10%（API契约验证）

**后端测试**:
```python
# 单元测试示例（服务层）
@pytest.mark.asyncio
async def test_nl_to_semantic_service():
    """测试自然语言到语义SQL转换"""
    service = NLToSemanticService(ollama_client=mock_ollama)
    result = await service.convert("显示总销售额", context={...})
    
    assert result.semantic_query.entities[0].name == "销售记录"
    assert result.confidence > 0.8

# 集成测试示例（端到端）
@pytest.mark.integration
async def test_query_flow(client: TestClient):
    """测试完整查询流程"""
    # 1. 登录
    token = await login_as_reader(client)
    
    # 2. 提交查询
    response = client.post("/api/v1/query/execute", 
        json={"question": "显示总销售额"},
        headers={"Authorization": f"Bearer {token}"}
    )
    
    # 3. 验证结果
    assert response.status_code == 200
    assert response.json()["results"]
```

**前端测试**:
```typescript
// 单元测试（组件）
describe('QueryInput', () => {
    it('应该提交用户问题', async () => {
        const onSubmit = vi.fn();
        render(<QueryInput onSubmit={onSubmit} />);
        
        await userEvent.type(screen.getByRole('textbox'), '显示总销售额');
        await userEvent.click(screen.getByRole('button', { name: '查询' }));
        
        expect(onSubmit).toHaveBeenCalledWith('显示总销售额');
    });
});

// E2E测试（Playwright）
test('用户可以执行查询并查看结果', async ({ page }) => {
    await page.goto('/login');
    await page.fill('[name="username"]', 'reader');
    await page.fill('[name="password"]', 'password');
    await page.click('button[type="submit"]');
    
    await page.fill('[placeholder="输入您的问题"]', '显示总销售额');
    await page.click('text=查询');
    
    await expect(page.locator('.query-results')).toBeVisible();
});
```

**覆盖率目标**（根据宪法）:
- 后端核心服务：95%+
- 后端整体：80%+
- 前端组件：70%+

---

### 10. Docker部署架构

#### 决策：Docker Compose多容器编排

**容器架构**:
```yaml
services:
  mysql:
    image: mysql:8.0
    # 系统元数据存储
    
  ollama:
    image: ollama/ollama:latest
    # 语言模型服务
    volumes:
      - ollama_models:/root/.ollama
    
  redis:
    image: redis:7-alpine
    # 会话缓存
    
  chatbi-server:
    build: ./chatbi-server
    depends_on:
      - mysql
      - ollama
      - redis
    environment:
      DATABASE_URL: mysql+pymysql://...
      OLLAMA_URL: http://ollama:11434
      REDIS_URL: redis://redis:6379
    
  chatbi-ui:
    build: ./chatbi-ui
    depends_on:
      - chatbi-server
    ports:
      - "3000:80"
```

**网络设计**:
- 内部网络：服务间通信
- 外部暴露：仅chatbi-ui（Nginx反向代理）

**数据持久化**:
- MySQL数据：volume挂载
- Ollama模型：volume挂载（避免重复下载）
- Redis：可选持久化（RDB快照）

---

## 技术栈总结

### 后端（chatbi-server）
- **语言**: Python 3.11
- **框架**: FastAPI 0.104+
- **ORM**: SQLAlchemy 2.0
- **验证**: Pydantic 2.0
- **认证**: python-jose (JWT), passlib (密码哈希)
- **数据库驱动**: PyMySQL, aiomysql (异步)
- **语言模型**: ollama-python
- **缓存**: redis-py
- **测试**: pytest, pytest-asyncio, pytest-cov, httpx
- **迁移**: Alembic
- **日志**: structlog

### 前端（chatbi-ui）
- **语言**: TypeScript 5.x
- **框架**: React 18
- **构建工具**: Vite
- **状态管理**: Zustand, TanStack Query
- **UI**: Tailwind CSS, Headless UI
- **HTTP客户端**: Axios
- **表单**: React Hook Form
- **路由**: React Router v6
- **测试**: Vitest, React Testing Library, Playwright

### 基础设施
- **容器化**: Docker, Docker Compose
- **数据库**: MySQL 8.0
- **缓存**: Redis 7
- **语言模型**: Ollama (本地)
- **反向代理**: Nginx (生产环境)

---

## 风险与缓解

### 风险1：Ollama模型准确率不足
- **缓解**: 
  - 选择专门的Code/SQL模型（CodeLlama）
  - 提供高质量few-shot示例
  - 收集用户反馈持续优化提示

### 风险2：查询性能问题
- **缓解**:
  - 查询结果缓存（相同问题）
  - 异步执行长查询
  - 数据库索引优化建议

### 风险3：语义模型维护复杂
- **缓解**:
  - 提供友好的UI向导
  - 自动模式发现减少手动输入
  - 模板和最佳实践指南

### 风险4：扩展性限制
- **缓解**:
  - 无状态后端设计（JWT）
  - Redis会话存储支持集群
  - 数据库连接池

---

## 下一步行动

1. ✅ 完成技术研究
2. → 创建数据模型（data-model.md）
3. → 定义API契约（contracts/openapi.yaml）
4. → 编写快速入门指南（quickstart.md）
5. → 更新AI代理上下文
6. → 生成任务清单（tasks.md）

