# ChatBI 快速入门指南

**项目**: ChatBI - 自然语言转SQL查询系统  
**版本**: 1.0.0  
**更新日期**: 2025-10-15

本指南帮助开发人员快速搭建ChatBI开发环境并运行第一个查询。

## 前置要求

### 必需软件

- **Docker** 20.10+ 和 **Docker Compose** 2.0+
- **Python** 3.11+ （后端开发）
- **Node.js** 20.x+ 和 **npm** 9+ （前端开发）
- **Git** 2.x+

### 可选工具

- **curl** 或 **Postman** （API测试）
- **VS Code** + Python/TypeScript扩展 （推荐IDE）

## 快速启动（5分钟）

### 1. 克隆仓库

```bash
git clone <repository-url>
cd chatbi-poc-spec-kit
```

### 2. 启动所有服务

```bash
# 使用Docker Compose一键启动
docker-compose up -d
```

这将启动：
- MySQL 8.0 (端口3306) - 系统元数据存储
- Redis 7 (端口6379) - 会话缓存
- Ollama (端口11434) - 语言模型服务
- chatbi-server (端口8000) - 后端API
- chatbi-ui (端口3000) - 前端应用

### 3. 初始化数据库

```bash
# 运行数据库迁移
docker exec chatbi-server alembic upgrade head

# 创建默认管理员用户
docker exec chatbi-server python -m scripts.create_admin
```

默认管理员账户：
- 用户名: `admin`
- 密码: `admin123` （⚠️ 生产环境请修改）

### 4. 下载语言模型

```bash
# 下载CodeLlama模型（约4GB）
docker exec ollama ollama pull codellama:7b-instruct
```

### 5. 访问应用

- **前端UI**: http://localhost:3000
- **后端API文档**: http://localhost:8000/docs
- **Redoc文档**: http://localhost:8000/redoc

### 6. 第一次查询

1. 在浏览器打开 http://localhost:3000
2. 使用 `admin` / `admin123` 登录
3. 创建数据库连接（连接到示例数据库）
4. 在查询框输入：`显示总销售额`
5. 查看结果！

---

## 后端开发设置

### 1. 本地Python环境

```bash
cd chatbi-server

# 创建虚拟环境
python3.11 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 安装依赖
pip install -r requirements.txt
pip install -r requirements-dev.txt
```

### 2. 配置环境变量

```bash
# 复制示例配置
cp .env.example .env

# 编辑.env文件
nano .env
```

关键配置：
```env
# 数据库
DATABASE_URL=mysql+pymysql://chatbi:password@localhost:3306/chatbi

# Redis
REDIS_URL=redis://localhost:6379/0

# Ollama
OLLAMA_URL=http://localhost:11434
OLLAMA_MODEL=codellama:7b-instruct

# JWT
JWT_SECRET_KEY=your-secret-key-change-in-production
JWT_ALGORITHM=HS256
JWT_ACCESS_TOKEN_EXPIRE_MINUTES=1440

# 安全
ENCRYPTION_KEY=your-32-byte-encryption-key-for-db-passwords
```

### 3. 运行数据库迁移

```bash
# 确保MySQL和Redis已启动
docker-compose up -d mysql redis ollama

# 运行迁移
alembic upgrade head

# 创建初始数据
python scripts/seed_data.py
```

### 4. 启动后端开发服务器

```bash
# 使用uvicorn启动（热重载）
uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
```

后端API现在运行在 http://localhost:8000

### 5. 运行测试

```bash
# 运行所有测试
pytest

# 运行带覆盖率报告的测试
pytest --cov=src --cov-report=html --cov-report=term

# 只运行单元测试
pytest tests/unit/

# 运行特定测试文件
pytest tests/unit/services/test_nl_to_semantic_service.py
```

覆盖率报告生成在 `htmlcov/index.html`

---

## 前端开发设置

### 1. 安装依赖

```bash
cd chatbi-ui

# 安装npm包
npm install
```

### 2. 配置环境变量

```bash
# 复制示例配置
cp .env.example .env.local

# 编辑.env.local
nano .env.local
```

配置：
```env
VITE_API_BASE_URL=http://localhost:8000/api/v1
VITE_APP_NAME=ChatBI
```

### 3. 启动前端开发服务器

```bash
# 启动Vite开发服务器（热重载）
npm run dev
```

前端应用现在运行在 http://localhost:5173

### 4. 运行测试

```bash
# 运行单元测试
npm run test

# 运行E2E测试（需要后端运行）
npm run test:e2e

# 生成覆盖率报告
npm run test:coverage
```

### 5. 构建生产版本

```bash
# 构建优化后的生产包
npm run build

# 预览生产构建
npm run preview
```

---

## 开发工作流

### 典型开发流程

1. **创建功能分支**
   ```bash
   git checkout -b feature/add-export-feature
   ```

2. **后端开发（TDD）**
   ```bash
   # 1. 编写失败的测试
   # tests/unit/services/test_export_service.py
   
   # 2. 运行测试（应该失败）
   pytest tests/unit/services/test_export_service.py
   
   # 3. 实现功能使测试通过
   # src/services/export_service.py
   
   # 4. 重构（保持测试绿色）
   
   # 5. 验证覆盖率
   pytest --cov=src.services.export_service
   ```

3. **前端开发**
   ```bash
   # 1. 创建组件
   # src/components/export/ExportButton.tsx
   
   # 2. 编写测试
   # tests/unit/components/ExportButton.test.tsx
   
   # 3. 运行测试
   npm run test
   
   # 4. 手动测试UI
   npm run dev
   ```

4. **代码质量检查**
   ```bash
   # 后端
   cd chatbi-server
   black src/              # 格式化
   isort src/              # 排序import
   flake8 src/             # 代码检查
   mypy src/               # 类型检查
   
   # 前端
   cd chatbi-ui
   npm run lint            # ESLint检查
   npm run format          # Prettier格式化
   npm run type-check      # TypeScript检查
   ```

5. **提交代码**
   ```bash
   git add .
   git commit -m "feat: 添加导出功能"
   git push origin feature/add-export-feature
   ```

6. **创建Pull Request**
   - 确保所有测试通过
   - 覆盖率达标（后端80%+，关键服务95%+）
   - 代码审查通过

### 宪法检查清单

在提交PR前，确保遵守项目宪法：

- [ ] ✅ 所有函数 <100行（或有注释说明理由）
- [ ] ✅ 所有新代码有单元测试
- [ ] ✅ 测试覆盖率达标（80%+ / 95%+）
- [ ] ✅ 代码分层清晰（models/services/api）
- [ ] ✅ 使用依赖注入
- [ ] ✅ 错误处理完善，日志记录
- [ ] ✅ 公共API有文档注释（中文）
- [ ] ✅ 复杂逻辑有解释注释（中文）
- [ ] ✅ README更新（如有新功能）

---

## 常见任务

### 添加新的API端点

1. **定义Pydantic模式**（`src/schemas/`）
   ```python
   # src/schemas/export.py
   class ExportRequest(BaseModel):
       query_id: UUID
       format: str  # "csv", "json", "excel"
   ```

2. **实现服务逻辑**（`src/services/`）
   ```python
   # src/services/export_service.py
   class ExportService:
       async def export_query_results(
           self, query_id: UUID, format: str
       ) -> bytes:
           """导出查询结果为指定格式"""
           # 实现逻辑（保持<100行）
   ```

3. **创建API路由**（`src/api/`）
   ```python
   # src/api/export.py
   from fastapi import APIRouter, Depends
   
   router = APIRouter(prefix="/export", tags=["export"])
   
   @router.post("/{query_id}")
   async def export_query(
       query_id: UUID,
       format: str,
       service: ExportService = Depends()
   ):
       data = await service.export_query_results(query_id, format)
       return Response(content=data, media_type="...")
   ```

4. **更新OpenAPI契约**（`specs/002-chatbi-chatbi-server/contracts/openapi.yaml`）

5. **编写测试**
   - 单元测试：`tests/unit/services/test_export_service.py`
   - 契约测试：`tests/contract/test_export_api.py`

### 创建数据库迁移

```bash
# 修改模型后创建迁移
cd chatbi-server
alembic revision --autogenerate -m "添加导出历史表"

# 检查生成的迁移文件
cat alembic/versions/xxxx_添加导出历史表.py

# 应用迁移
alembic upgrade head

# 回滚（如果需要）
alembic downgrade -1
```

### 添加新的语义模型功能

1. **扩展数据模型**（`src/models/semantic_*.py`）
2. **更新服务逻辑**（`src/services/semantic_service.py`）
3. **更新前端组件**（`chatbi-ui/src/components/semantic/`）
4. **编写集成测试**（测试完整流程）

### 调试Ollama查询转换

```bash
# 直接测试Ollama
curl http://localhost:11434/api/generate -d '{
  "model": "codellama:7b-instruct",
  "prompt": "将以下自然语言转换为SQL: 显示总销售额",
  "stream": false
}'

# 查看后端日志
docker logs -f chatbi-server

# 启用详细日志
export LOG_LEVEL=DEBUG
uvicorn src.main:app --reload
```

---

## 故障排查

### 问题：Docker容器启动失败

```bash
# 查看容器状态
docker-compose ps

# 查看日志
docker-compose logs <service-name>

# 重新构建并启动
docker-compose down
docker-compose up --build -d
```

### 问题：数据库连接失败

```bash
# 检查MySQL是否运行
docker ps | grep mysql

# 测试连接
mysql -h 127.0.0.1 -P 3306 -u chatbi -p

# 重置数据库
docker-compose down -v  # ⚠️ 删除所有数据
docker-compose up -d mysql
alembic upgrade head
```

### 问题：Ollama模型加载慢

```bash
# 检查已下载的模型
docker exec ollama ollama list

# 使用更小的模型
docker exec ollama ollama pull codellama:7b  # 替代7b-instruct

# 查看Ollama日志
docker logs ollama
```

### 问题：前端无法连接后端

1. 检查 `.env.local` 中 `VITE_API_BASE_URL` 是否正确
2. 检查CORS配置（`src/main.py`）
3. 查看浏览器控制台网络选项卡
4. 确认后端正在运行：`curl http://localhost:8000/api/v1/health`

### 问题：测试覆盖率不足

```bash
# 查看详细覆盖率报告
pytest --cov=src --cov-report=term-missing

# 找出未覆盖的行
pytest --cov=src --cov-report=html
open htmlcov/index.html
```

---

## 生产部署准备

### 安全检查清单

- [ ] 更改所有默认密码
- [ ] 生成强随机JWT密钥
- [ ] 配置HTTPS/TLS
- [ ] 启用防火墙规则
- [ ] 设置数据库备份
- [ ] 配置日志聚合
- [ ] 启用监控告警

### 性能优化

- [ ] 配置数据库连接池
- [ ] 启用Redis持久化
- [ ] 设置Nginx反向代理
- [ ] 配置CDN（前端静态资源）
- [ ] 优化Ollama模型（量化版本）

### 部署步骤（示例：Docker Swarm）

```bash
# 1. 构建生产镜像
docker-compose -f docker-compose.prod.yml build

# 2. 推送到镜像仓库
docker-compose -f docker-compose.prod.yml push

# 3. 初始化Swarm
docker swarm init

# 4. 部署栈
docker stack deploy -c docker-compose.prod.yml chatbi

# 5. 验证服务
docker stack services chatbi
```

---

## 参考资源

### 文档

- [功能规格](./spec.md) - 完整需求文档
- [实施计划](./plan.md) - 技术架构和设计决策
- [数据模型](./data-model.md) - 数据库模式和实体关系
- [API契约](./contracts/openapi.yaml) - RESTful API规范

### 工具链

- [FastAPI](https://fastapi.tiangolo.com/) - 后端框架文档
- [SQLAlchemy](https://docs.sqlalchemy.org/) - ORM文档
- [Ollama](https://ollama.ai/library) - 语言模型文档
- [React](https://react.dev/) - 前端框架文档
- [Vite](https://vitejs.dev/) - 构建工具文档

### 社区

- 项目Wiki: <wiki-url>
- 问题追踪: <issues-url>
- 讨论区: <discussions-url>

---

## 下一步

完成快速入门后，建议：

1. 阅读[功能规格](./spec.md)了解所有用户故事
2. 查看[数据模型](./data-model.md)理解系统架构
3. 尝试创建自己的语义模型
4. 探索API文档: http://localhost:8000/docs
5. 运行`/speckit.tasks`生成详细任务清单并开始开发

**祝开发愉快！** 🚀

