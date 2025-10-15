# 实施计划：查询结果智能可视化

**分支**: `003-` | **日期**: 2025-10-15 | **规格**: [spec.md](spec.md)
**输入**: 功能规格来自 `/specs/003-/spec.md`

**说明**: 本模板由 `/speckit.plan` 命令填写。查看 `.specify/templates/commands/plan.md` 了解执行工作流程。

## 摘要

查询结果智能可视化功能为ChatBI系统增加了强大的数据可视化能力。系统能够根据查询结果的数据特征（字段类型、数据分布、数据量等）自动推荐最适合的图表类型，并支持8种常见图表（表格、折线图、饼图、柱状图、条形图、散点图、分组柱状图、面积图）。用户可以灵活切换图表类型、与图表交互（悬停、点击、缩放）、导出为图片/Excel、自定义图表配置。技术实现采用前端图表库（Apache ECharts）+ 后端推荐引擎的架构，确保高性能渲染和准确的智能推荐。

## 技术上下文

**语言/版本**: 
- 前端: TypeScript 5.x / React 18（与现有chatbi-ui一致）
- 后端: Python 3.11（与现有chatbi-server一致）

**主要依赖**: 
- 前端: 
  - Apache ECharts 5.5+ （图表库，支持所有图表类型，中文友好）
  - echarts-for-react 3.0+ （React封装）
  - xlsx 0.18+ （Excel导出）
  - html2canvas 1.4+ （图表截图导出）
- 后端: 
  - pandas 2.0+ （数据分析，用于推荐引擎）
  - openpyxl 3.1+ （Excel文件生成，服务端）
  - 现有FastAPI、SQLAlchemy（扩展现有API和模型）

**存储**: 
- MySQL 8.0+（存储可视化元数据、图表配置、用户偏好）
- Redis（缓存图表推荐结果，提升性能）

**测试**: 
- 前端: Vitest（单元测试组件），Playwright（E2E测试图表交互）
- 后端: pytest（推荐引擎逻辑测试）

**目标平台**: Web应用（桌面 + 移动响应式）

**项目类型**: Web应用增强（扩展现有chatbi-server和chatbi-ui）

**性能目标**: 
- 图表渲染时间 <2秒（95%情况）
- 图表切换响应 <1秒
- 支持1000+数据点的流畅渲染
- 推荐引擎响应 <500ms

**约束**: 
- 图表必须支持中文字符（标签、提示、图例）
- 移动设备图表自适应
- 导出的图片/文件质量满足演示需求
- 大数据集（1000+行）需自动聚合或分页
- 图表渲染不阻塞页面其他功能

**规模/范围**: 
- 支持8种图表类型
- 6条推荐规则
- 每个用户可保存多个图表配置偏好
- 单次查询结果最大10,000行（与现有查询限制一致）

## 宪法检查

*门禁：必须在第0阶段研究之前通过。在第1阶段设计后重新检查。*

### ✅ I. 函数大小规范
- **要求**: 后端每个函数不超过100行
- **状态**: ✅ 合规
- **实施**: 
  - 推荐引擎拆分为多个小函数（字段类型检测、数据分布分析、规则匹配、置信度计算）
  - 数据导出逻辑分离为独立的服务函数
  - 前端组件按单一职责拆分（图表渲染、类型切换器、配置面板、导出按钮）

### ✅ II. 测试驱动开发（不可协商）
- **要求**: 所有后端代码必须有单元测试，先写测试
- **状态**: ✅ 合规
- **实施**: 
  - 推荐引擎核心逻辑TDD开发（先写测试用例，再实现推荐算法）
  - 前端组件测试（Vitest组件渲染测试，模拟图表交互）
  - E2E测试覆盖完整可视化流程

### ✅ III. 代码覆盖率标准
- **要求**: 最低80%行覆盖率，关键业务逻辑95%+
- **状态**: ✅ 合规
- **实施**: 
  - 推荐引擎核心逻辑要求95%+覆盖率（关键业务逻辑）
  - API端点和服务层80%+覆盖率
  - 前端组件70%+覆盖率（工具标准）

### ✅ IV. 后端最佳实践
- **要求**: 关注点分离、依赖注入、错误处理、输入验证、结构化日志
- **状态**: ✅ 合规
- **实施**: 
  - 分层架构: 
    - models（VisualizationMetadata, ChartConfiguration）
    - services（ChartRecommendationService, ExportService）
    - api（扩展现有query端点，新增visualization端点）
  - 依赖注入用于推荐引擎和导出服务
  - 错误处理: 图表渲染失败回退到表格，导出失败提供重试

### ✅ V. 可维护性与文档
- **要求**: 公共API文档化、复杂算法注释、README、中文注释
- **状态**: ✅ 合规
- **实施**: 
  - 推荐引擎算法有详细中文注释（解释每条规则的业务逻辑）
  - 前端组件有PropTypes/TypeScript类型定义
  - README包含可视化功能使用指南
  - API文档更新（OpenAPI）

### ✅ VI. 中文语言沟通
- **要求**: 规格、计划、文档使用中文，代码注释中文，用户界面中文
- **状态**: ✅ 合规
- **实施**: 
  - 所有文档使用中文
  - UI界面元素（图表标题、提示、错误消息）中文
  - 推荐理由文本中文
  - 代码注释中文
  - 技术标识符（变量名、函数名）英文（行业标准）

**门禁结果**: ✅ 通过 - 所有宪法原则已考虑并纳入设计

## 项目结构

### 文档（本功能）

```
specs/003-/
├── plan.md              # 本文件 (/speckit.plan 命令输出)
├── research.md          # 第0阶段输出 (/speckit.plan 命令)
├── data-model.md        # 第1阶段输出 (/speckit.plan 命令)
├── quickstart.md        # 第1阶段输出 (/speckit.plan 命令)
├── contracts/           # 第1阶段输出 (/speckit.plan 命令)
│   ├── visualization-api.yaml   # 可视化API扩展
│   └── README.md        # 契约说明文档
├── checklists/          # 质量检查清单
│   └── requirements.md  # 需求质量检查清单
└── tasks.md             # 第2阶段输出 (/speckit.tasks 命令 - 不由 /speckit.plan 创建)
```

### 源代码（仓库根目录，扩展现有结构）

```
chatbi-poc-spec-kit/
│
├── chatbi-server/               # 后端服务（扩展）
│   ├── src/
│   │   ├── models/              # 数据模型（新增）
│   │   │   ├── visualization_metadata.py    # 可视化元数据模型
│   │   │   └── chart_configuration.py       # 图表配置模型
│   │   │
│   │   ├── schemas/             # Pydantic模式（新增）
│   │   │   └── visualization.py # 可视化相关模式
│   │   │
│   │   ├── services/            # 业务逻辑服务（新增）
│   │   │   ├── chart_recommendation_service.py  # 图表推荐引擎
│   │   │   ├── data_profiler_service.py         # 数据轮廓分析
│   │   │   └── export_service.py                # 导出服务
│   │   │
│   │   ├── api/                 # API路由（扩展）
│   │   │   └── visualization.py # 可视化端点
│   │   │
│   │   └── utils/               # 工具函数（新增）
│   │       └── chart_rules.py   # 图表推荐规则定义
│   │
│   └── tests/                   # 测试（新增）
│       ├── unit/
│       │   └── services/
│       │       ├── test_chart_recommendation_service.py
│       │       └── test_data_profiler_service.py
│       └── integration/
│           └── test_visualization_api.py
│
├── chatbi-ui/                   # 前端应用（扩展）
│   ├── src/
│   │   ├── components/          # UI组件（新增）
│   │   │   └── visualization/
│   │   │       ├── ChartRenderer.tsx        # 图表渲染器（统一入口）
│   │   │       ├── ChartTypeSelector.tsx    # 图表类型切换器
│   │   │       ├── ChartConfigPanel.tsx     # 图表配置面板
│   │   │       ├── ChartExportButton.tsx    # 导出按钮
│   │   │       ├── ChartRecommendation.tsx  # 推荐说明组件
│   │   │       ├── charts/                  # 各类图表组件
│   │   │       │   ├── TableChart.tsx       # 表格视图
│   │   │       │   ├── LineChart.tsx        # 折线图
│   │   │       │   ├── BarChart.tsx         # 柱状图
│   │   │       │   ├── PieChart.tsx         # 饼图
│   │   │       │   ├── ScatterChart.tsx     # 散点图
│   │   │       │   ├── GroupedBarChart.tsx  # 分组柱状图
│   │   │       │   └── AreaChart.tsx        # 面积图
│   │   │       └── hooks/
│   │   │           ├── useChartRecommendation.ts # 推荐hook
│   │   │           ├── useChartRenderer.ts       # 渲染hook
│   │   │           └── useChartExport.ts         # 导出hook
│   │   │
│   │   ├── pages/               # 页面组件（修改）
│   │   │   └── QueryPage.tsx    # 集成可视化组件
│   │   │
│   │   ├── services/            # API客户端（扩展）
│   │   │   └── visualizationService.ts  # 可视化API调用
│   │   │
│   │   ├── stores/              # 状态管理（扩展）
│   │   │   └── visualizationStore.ts    # 可视化状态
│   │   │
│   │   ├── types/               # TypeScript类型（新增）
│   │   │   └── visualization.ts # 可视化类型定义
│   │   │
│   │   └── utils/               # 工具函数（新增）
│   │       ├── chartHelpers.ts  # 图表辅助函数
│   │       └── exportHelpers.ts # 导出辅助函数
│   │
│   └── tests/                   # 前端测试（新增）
│       ├── unit/
│       │   └── components/
│       │       └── visualization/
│       │           ├── ChartRenderer.test.tsx
│       │           └── ChartTypeSelector.test.tsx
│       └── e2e/
│           └── visualization-flow.spec.ts   # E2E可视化流程测试
│
└── .specify/                    # 规格工具配置（保持不变）
```

**结构决策**: 本功能作为现有ChatBI系统的增强，扩展chatbi-server和chatbi-ui。后端新增推荐引擎服务和可视化元数据模型，前端新增图表组件库和可视化页面集成。采用模块化设计，图表组件可独立复用。

## 复杂度追踪

本项目遵守所有宪法原则，无需记录违规。

| 潜在关注点 | 为何需要 | 对齐方式 |
|-----------|---------|---------|
| 前端图表库依赖（Apache ECharts） | 业务需求：支持8种图表类型，中文友好 | 使用成熟开源库，减少开发复杂度，专注业务逻辑 |
| 推荐引擎多条规则 | 业务需求：智能推荐不同场景的图表 | 规则拆分为独立函数，每条规则<100行，可独立测试 |
| 导出功能（PNG/CSV/Excel） | 用户需求：在报告中使用图表 | 每种导出格式独立服务函数，单一职责 |
