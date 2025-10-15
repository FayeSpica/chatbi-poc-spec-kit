---
description: "查询结果智能可视化功能任务清单"
---

# 任务清单：查询结果智能可视化

**输入**: 设计文档来自 `/specs/003-/`
**前置条件**: plan.md（必需）、spec.md（必需）、data-model.md、contracts/、research.md、quickstart.md

**测试**: 根据宪法要求，所有后端代码必须有单元测试。测试任务包含在每个用户故事中。

**组织**: 任务按用户故事分组，以实现每个故事的独立实施和测试。

## 格式：`[ID] [P?] [Story] 描述`
- **[P]**: 可并行运行（不同文件，无依赖）
- **[Story]**: 任务所属的用户故事（如US1、US2、US3）
- 在描述中包含确切的文件路径

## 路径约定
- **Web应用**: `chatbi-server/src/`, `chatbi-ui/src/`
- 本项目扩展现有ChatBI系统（002-chatbi-chatbi-server）
- 前端路径基于chatbi-ui，后端路径基于chatbi-server

---

## 第1阶段：设置（项目初始化）

**目的**: 安装依赖和基础配置

- [ ] T001 [P] 安装前端图表库依赖（echarts 5.5+, echarts-for-react 3.0+）在chatbi-ui/package.json
- [ ] T002 [P] 安装前端导出库依赖（html2canvas 1.4+, xlsx 0.18+）在chatbi-ui/package.json
- [ ] T003 [P] 安装后端数据分析依赖（pandas 2.0+）在chatbi-server/requirements.txt
- [ ] T004 [P] 安装后端Excel导出依赖（openpyxl 3.1+）在chatbi-server/requirements.txt
- [ ] T005 创建数据库迁移脚本：添加可视化元数据表在chatbi-server/alembic/versions/

---

## 第2阶段：基础设施（阻塞性前置条件）

**目的**: 所有用户故事依赖的核心基础设施

**⚠️ 关键**: 在此阶段完成之前，任何用户故事工作都不能开始

- [ ] T006 创建TypeScript类型定义文件chatbi-ui/src/types/visualization.ts（ChartType, DataProfile, ChartRecommendation等）
- [ ] T007 [P] 创建VisualizationMetadata数据模型在chatbi-server/src/models/visualization_metadata.py
- [ ] T008 [P] 创建UserVisualizationPreference数据模型在chatbi-server/src/models/user_visualization_preference.py
- [ ] T009 扩展QueryRecord模型，添加has_visualization字段在chatbi-server/src/models/query_record.py
- [ ] T010 创建Pydantic可视化模式在chatbi-server/src/schemas/visualization.py
- [ ] T011 运行数据库迁移（alembic upgrade head）
- [ ] T012 [P] 创建前端可视化状态管理store在chatbi-ui/src/stores/visualizationStore.ts
- [ ] T013 [P] 创建颜色方案工具文件chatbi-ui/src/utils/chartThemes.ts

**检查点**: 基础设施就绪 - 用户故事实施现在可以并行开始

---

## 第3阶段：用户故事 1 - 自动图表推荐（优先级：P1）🎯 MVP

**目标**: 系统根据查询结果数据特征自动推荐最适合的图表类型并默认展示

**独立测试**: 执行不同类型的查询（时间序列、分类汇总、占比分析），验证系统是否推荐正确的图表类型

### 用户故事1的测试（根据宪法要求）⚠️

**注意：先写这些测试，确保它们失败后再实施**

- [ ] T014 [P] [US1] 后端单元测试：测试数据轮廓分析服务在chatbi-server/tests/unit/services/test_data_profiler_service.py
- [ ] T015 [P] [US1] 后端单元测试：测试图表推荐引擎（时间序列→折线图）在chatbi-server/tests/unit/services/test_chart_recommendation_service.py
- [ ] T016 [P] [US1] 后端单元测试：测试图表推荐引擎（分类→柱状图）在chatbi-server/tests/unit/services/test_chart_recommendation_service.py
- [ ] T017 [P] [US1] 后端单元测试：测试图表推荐引擎（占比→饼图）在chatbi-server/tests/unit/services/test_chart_recommendation_service.py
- [ ] T018 [P] [US1] 契约测试：验证推荐API端点契约在chatbi-server/tests/contract/test_visualization_api.py
- [ ] T019 [P] [US1] 前端单元测试：测试ChartRecommendation组件渲染在chatbi-ui/tests/unit/components/visualization/ChartRecommendation.test.tsx

### 用户故事1的实施

**后端推荐引擎**:

- [ ] T020 [P] [US1] 创建图表推荐规则定义文件chatbi-server/src/utils/chart_rules.py
- [ ] T021 [US1] 实现DataProfilerService（分析数据特征）在chatbi-server/src/services/data_profiler_service.py（依赖T020）
- [ ] T022 [US1] 实现ChartRecommendationService核心推荐引擎在chatbi-server/src/services/chart_recommendation_service.py（依赖T021）
- [ ] T023 [US1] 添加推荐理由生成逻辑在chatbi-server/src/services/chart_recommendation_service.py

**后端API端点**:

- [ ] T024 [US1] 创建可视化API路由文件chatbi-server/src/api/visualization.py
- [ ] T025 [US1] 实现POST /query/{query_id}/visualization/recommend端点在chatbi-server/src/api/visualization.py（依赖T022）
- [ ] T026 [US1] 实现GET /query/{query_id}/visualization端点在chatbi-server/src/api/visualization.py
- [ ] T027 [US1] 实现POST /query/{query_id}/visualization端点（保存元数据）在chatbi-server/src/api/visualization.py
- [ ] T028 [US1] 将可视化路由注册到主应用在chatbi-server/src/main.py

**前端组件**:

- [ ] T029 [P] [US1] 创建ChartRecommendation展示组件chatbi-ui/src/components/visualization/ChartRecommendation.tsx
- [ ] T030 [P] [US1] 创建useChartRecommendation自定义Hook在chatbi-ui/src/hooks/useChartRecommendation.ts
- [ ] T031 [P] [US1] 创建可视化API服务客户端chatbi-ui/src/services/visualizationService.ts
- [ ] T032 [US1] 在QueryPage中集成推荐组件chatbi-ui/src/pages/QueryPage.tsx（依赖T029, T030）

**检查点**: 此时，用户故事1应完全功能且可独立测试 - 查询后自动显示推荐图表类型和理由

---

## 第4阶段：用户故事 2 - 多图表类型切换（优先级：P2）

**目标**: 用户可以手动切换到其他图表类型（表格、折线图、饼图、柱状图等）

**独立测试**: 测试用户是否能成功切换图表类型，且每种图表都能正确渲染相同的数据集

### 用户故事2的测试⚠️

- [ ] T033 [P] [US2] 前端单元测试：测试ChartTypeSelector组件在chatbi-ui/tests/unit/components/visualization/ChartTypeSelector.test.tsx
- [ ] T034 [P] [US2] 前端单元测试：测试ChartRenderer组件（折线图）在chatbi-ui/tests/unit/components/visualization/ChartRenderer.test.tsx
- [ ] T035 [P] [US2] 前端单元测试：测试ChartRenderer组件（柱状图）在chatbi-ui/tests/unit/components/visualization/ChartRenderer.test.tsx
- [ ] T036 [P] [US2] 集成测试：测试图表切换流程在chatbi-server/tests/integration/test_visualization_flow.py

### 用户故事2的实施

**前端图表组件**（可并行开发）:

- [ ] T037 [P] [US2] 创建TableChart组件（表格视图）在chatbi-ui/src/components/visualization/charts/TableChart.tsx
- [ ] T038 [P] [US2] 创建LineChart组件（折线图）在chatbi-ui/src/components/visualization/charts/LineChart.tsx
- [ ] T039 [P] [US2] 创建BarChart组件（柱状图）在chatbi-ui/src/components/visualization/charts/BarChart.tsx
- [ ] T040 [P] [US2] 创建PieChart组件（饼图）在chatbi-ui/src/components/visualization/charts/PieChart.tsx
- [ ] T041 [P] [US2] 创建ScatterChart组件（散点图）在chatbi-ui/src/components/visualization/charts/ScatterChart.tsx
- [ ] T042 [P] [US2] 创建GroupedBarChart组件（分组柱状图）在chatbi-ui/src/components/visualization/charts/GroupedBarChart.tsx
- [ ] T043 [P] [US2] 创建AreaChart组件（面积图）在chatbi-ui/src/components/visualization/charts/AreaChart.tsx

**图表切换器和渲染器**:

- [ ] T044 [US2] 创建ChartTypeSelector组件（图表类型切换器）在chatbi-ui/src/components/visualization/ChartTypeSelector.tsx
- [ ] T045 [US2] 创建统一ChartRenderer组件（根据类型选择图表）在chatbi-ui/src/components/visualization/ChartRenderer.tsx（依赖T037-T043）
- [ ] T046 [US2] 实现图表类型适用性判断逻辑在chatbi-ui/src/utils/chartHelpers.ts
- [ ] T047 [US2] 创建useChartRenderer自定义Hook在chatbi-ui/src/hooks/useChartRenderer.ts（依赖T045）

**用户偏好记忆**:

- [ ] T048 [US2] 在visualizationStore中添加图表类型偏好管理在chatbi-ui/src/stores/visualizationStore.ts
- [ ] T049 [US2] 实现用户偏好持久化逻辑（localStorage）在chatbi-ui/src/stores/visualizationStore.ts

**页面集成**:

- [ ] T050 [US2] 在QueryPage中集成ChartTypeSelector和ChartRenderer在chatbi-ui/src/pages/QueryPage.tsx（依赖T044, T047）

**检查点**: 此时，用户故事1和2都应独立工作 - 用户可以看到推荐并切换图表类型

---

## 第5阶段：用户故事 3 - 交互式图表探索（优先级：P3）

**目标**: 用户可以与图表交互（悬停查看数值、点击筛选、缩放等）

**独立测试**: 通过与已渲染的图表进行各种交互操作，验证响应是否正确

### 用户故事3的测试⚠️

- [ ] T051 [P] [US3] E2E测试：测试图表悬停交互在chatbi-ui/tests/e2e/visualization-interaction.spec.ts
- [ ] T052 [P] [US3] E2E测试：测试图表缩放功能在chatbi-ui/tests/e2e/visualization-interaction.spec.ts
- [ ] T053 [P] [US3] 前端单元测试：测试表格排序功能在chatbi-ui/tests/unit/components/visualization/TableChart.test.tsx

### 用户故事3的实施

**悬停提示（Tooltip）**:

- [ ] T054 [P] [US3] 为LineChart添加悬停提示配置在chatbi-ui/src/components/visualization/charts/LineChart.tsx
- [ ] T055 [P] [US3] 为BarChart添加悬停提示配置在chatbi-ui/src/components/visualization/charts/BarChart.tsx
- [ ] T056 [P] [US3] 为PieChart添加悬停提示配置在chatbi-ui/src/components/visualization/charts/PieChart.tsx

**图例交互**:

- [ ] T057 [P] [US3] 为多系列图表添加图例交互（显示/隐藏）在chatbi-ui/src/components/visualization/charts/LineChart.tsx
- [ ] T058 [P] [US3] 为分组柱状图添加图例交互在chatbi-ui/src/components/visualization/charts/GroupedBarChart.tsx

**缩放功能**:

- [ ] T059 [US3] 为时间序列图表添加dataZoom配置在chatbi-ui/src/components/visualization/charts/LineChart.tsx
- [ ] T060 [US3] 为柱状图添加dataZoom配置在chatbi-ui/src/components/visualization/charts/BarChart.tsx

**表格排序**:

- [ ] T061 [US3] 在TableChart中集成TanStack Table排序功能在chatbi-ui/src/components/visualization/charts/TableChart.tsx

**大数据集优化**:

- [ ] T062 [US3] 实现数据聚合逻辑（1000+数据点）在chatbi-ui/src/utils/chartHelpers.ts
- [ ] T063 [US3] 为图表启用ECharts大数据模式配置在chatbi-ui/src/components/visualization/ChartRenderer.tsx
- [ ] T064 [US3] 为TableChart添加虚拟滚动（TanStack Virtual）在chatbi-ui/src/components/visualization/charts/TableChart.tsx

**移动设备触摸优化**:

- [ ] T065 [US3] 添加响应式图表配置（移动vs桌面）在chatbi-ui/src/utils/chartHelpers.ts
- [ ] T066 [US3] 在ChartRenderer中应用响应式配置在chatbi-ui/src/components/visualization/ChartRenderer.tsx（依赖T065）

**检查点**: 所有三个用户故事现在都应独立功能 - 推荐、切换、交互都工作

---

## 第6阶段：用户故事 4 - 图表导出与分享（优先级：P4）

**目标**: 用户可以导出图表为图片格式或包含数据的文件

**独立测试**: 测试各种图表的导出功能，验证导出的文件格式和质量

### 用户故事4的测试⚠️

- [ ] T067 [P] [US4] 后端单元测试：测试Excel导出服务在chatbi-server/tests/unit/services/test_export_service.py
- [ ] T068 [P] [US4] 契约测试：验证导出API端点在chatbi-server/tests/contract/test_export_api.py
- [ ] T069 [P] [US4] 前端单元测试：测试导出按钮组件在chatbi-ui/tests/unit/components/visualization/ChartExportButton.test.tsx

### 用户故事4的实施

**后端导出服务**:

- [ ] T070 [P] [US4] 创建ExportService类在chatbi-server/src/services/export_service.py
- [ ] T071 [US4] 实现Excel导出功能（含数据和图表）在chatbi-server/src/services/export_service.py（依赖T070）
- [ ] T072 [US4] 实现CSV导出功能在chatbi-server/src/services/export_service.py（依赖T070）

**后端API端点**:

- [ ] T073 [US4] 实现POST /query/{query_id}/visualization/export端点在chatbi-server/src/api/visualization.py（依赖T071, T072）
- [ ] T074 [US4] 添加导出历史记录到VisualizationMetadata在chatbi-server/src/api/visualization.py

**前端导出功能**:

- [ ] T075 [P] [US4] 创建导出辅助函数文件chatbi-ui/src/utils/exportHelpers.ts
- [ ] T076 [US4] 实现PNG导出功能（html2canvas）在chatbi-ui/src/utils/exportHelpers.ts（依赖T075）
- [ ] T077 [US4] 实现CSV导出功能（前端）在chatbi-ui/src/utils/exportHelpers.ts（依赖T075）
- [ ] T078 [US4] 实现Excel导出功能（调用后端API）在chatbi-ui/src/utils/exportHelpers.ts（依赖T075）

**前端导出组件**:

- [ ] T079 [US4] 创建ChartExportButton组件在chatbi-ui/src/components/visualization/ChartExportButton.tsx（依赖T076-T078）
- [ ] T080 [US4] 创建useChartExport自定义Hook在chatbi-ui/src/hooks/useChartExport.ts（依赖T079）
- [ ] T081 [US4] 在QueryPage中集成导出按钮在chatbi-ui/src/pages/QueryPage.tsx（依赖T079）

**中文字符支持**:

- [ ] T082 [US4] 确保CSV导出添加BOM（中文不乱码）在chatbi-ui/src/utils/exportHelpers.ts
- [ ] T083 [US4] 确保Excel导出正确处理中文在chatbi-server/src/services/export_service.py

**检查点**: 所有四个用户故事现在都应独立工作 - 推荐、切换、交互、导出

---

## 第7阶段：用户故事 5 - 图表配置与自定义（优先级：P5）

**目标**: 高级用户可以自定义图表配置（颜色、标题、坐标轴标签等）

**独立测试**: 测试各种配置选项是否生效

### 用户故事5的测试⚠️

- [ ] T084 [P] [US5] 后端单元测试：测试用户偏好API在chatbi-server/tests/unit/api/test_user_preferences.py
- [ ] T085 [P] [US5] 前端单元测试：测试配置面板组件在chatbi-ui/tests/unit/components/visualization/ChartConfigPanel.test.tsx

### 用户故事5的实施

**后端用户偏好API**:

- [ ] T086 [US5] 实现GET /users/me/visualization/preferences端点在chatbi-server/src/api/visualization.py
- [ ] T087 [US5] 实现PUT /users/me/visualization/preferences端点在chatbi-server/src/api/visualization.py

**前端配置面板**:

- [ ] T088 [P] [US5] 创建ChartConfigPanel组件在chatbi-ui/src/components/visualization/ChartConfigPanel.tsx
- [ ] T089 [US5] 添加标题自定义功能在chatbi-ui/src/components/visualization/ChartConfigPanel.tsx（依赖T088）
- [ ] T090 [US5] 添加颜色方案选择器在chatbi-ui/src/components/visualization/ChartConfigPanel.tsx（依赖T088）
- [ ] T091 [US5] 添加图例位置调整在chatbi-ui/src/components/visualization/ChartConfigPanel.tsx（依赖T088）
- [ ] T092 [US5] 添加坐标轴标签自定义在chatbi-ui/src/components/visualization/ChartConfigPanel.tsx（依赖T088）

**配置应用逻辑**:

- [ ] T093 [US5] 在ChartRenderer中应用自定义配置在chatbi-ui/src/components/visualization/ChartRenderer.tsx
- [ ] T094 [US5] 实现配置持久化（保存到用户偏好）在chatbi-ui/src/services/visualizationService.ts

**页面集成**:

- [ ] T095 [US5] 在QueryPage中添加配置面板按钮和弹窗在chatbi-ui/src/pages/QueryPage.tsx（依赖T088）

**检查点**: 所有用户故事现在都应独立功能 - 完整的可视化功能集

---

## 第8阶段：优化与跨领域关注点

**目的**: 影响多个用户故事的改进

- [ ] T096 [P] 添加可视化功能使用文档在chatbi-ui/README.md
- [ ] T097 [P] 更新主README，添加可视化功能说明在README.md
- [ ] T098 [P] 创建可视化组件Storybook故事在chatbi-ui/src/components/visualization/*.stories.tsx
- [ ] T099 代码清理和重构（确保所有函数<100行）
- [ ] T100 性能优化：图表渲染性能测试和优化
- [ ] T101 [P] 添加错误边界组件（图表渲染失败处理）在chatbi-ui/src/components/visualization/ChartErrorBoundary.tsx
- [ ] T102 暗色模式适配（图表颜色方案）在chatbi-ui/src/utils/chartThemes.ts
- [ ] T103 运行完整测试套件并验证覆盖率（后端80%+，推荐引擎95%+）
- [ ] T104 运行quickstart.md中的验证场景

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
- **用户故事 2（P2）**: 可在基础设施（第2阶段）后开始 - 依赖US1的推荐结果，但可独立测试
- **用户故事 3（P3）**: 可在基础设施（第2阶段）后开始 - 增强US2的图表，但US2图表可先以基础版本工作
- **用户故事 4（P4）**: 可在基础设施（第2阶段）后开始 - 独立功能，无依赖
- **用户故事 5（P5）**: 可在基础设施（第2阶段）后开始 - 独立功能，无依赖

### 每个用户故事内部

- 测试必须先写并失败后再实施（TDD）
- 数据模型在服务之前
- 服务在端点之前
- 后端在前端集成之前（或并行开发）
- 故事完成后再转到下一个优先级

### 并行机会

- 所有标记为[P]的设置任务可并行运行
- 所有标记为[P]的基础设施任务可并行运行（在第2阶段内）
- 一旦基础设施阶段完成，所有用户故事可并行开始（如果团队容量允许）
- 用户故事内标记为[P]的测试可并行运行
- 用户故事内标记为[P]的模型可并行运行
- 不同用户故事可由不同团队成员并行工作

---

## 用户故事1的并行示例

```bash
# 同时启动用户故事1的所有测试（TDD）:
任务: "后端单元测试：测试数据轮廓分析服务在chatbi-server/tests/unit/services/test_data_profiler_service.py"
任务: "后端单元测试：测试图表推荐引擎（时间序列→折线图）在chatbi-server/tests/unit/services/test_chart_recommendation_service.py"
任务: "后端单元测试：测试图表推荐引擎（分类→柱状图）在chatbi-server/tests/unit/services/test_chart_recommendation_service.py"
任务: "契约测试：验证推荐API端点契约在chatbi-server/tests/contract/test_visualization_api.py"
任务: "前端单元测试：测试ChartRecommendation组件渲染在chatbi-ui/tests/unit/components/visualization/ChartRecommendation.test.tsx"

# 同时启动用户故事1的后端服务:
任务: "创建图表推荐规则定义文件chatbi-server/src/utils/chart_rules.py"
# (然后并行实施依赖的服务)

# 同时启动用户故事1的前端组件:
任务: "创建ChartRecommendation展示组件chatbi-ui/src/components/visualization/ChartRecommendation.tsx"
任务: "创建useChartRecommendation自定义Hook在chatbi-ui/src/hooks/useChartRecommendation.ts"
任务: "创建可视化API服务客户端chatbi-ui/src/services/visualizationService.ts"
```

---

## 实施策略

### MVP优先（仅用户故事1）

1. 完成第1阶段：设置
2. 完成第2阶段：基础设施（关键 - 阻塞所有故事）
3. 完成第3阶段：用户故事1
4. **停止并验证**: 独立测试用户故事1
5. 如果准备好就部署/演示

### 增量交付

1. 完成设置 + 基础设施 → 基础就绪
2. 添加用户故事1 → 独立测试 → 部署/演示（MVP！）
3. 添加用户故事2 → 独立测试 → 部署/演示
4. 添加用户故事3 → 独立测试 → 部署/演示
5. 添加用户故事4 → 独立测试 → 部署/演示
6. 添加用户故事5 → 独立测试 → 部署/演示
7. 每个故事都在不破坏先前故事的情况下增加价值

### 并行团队策略

有多个开发人员时：

1. 团队一起完成设置 + 基础设施
2. 一旦基础设施完成：
   - 开发人员A：用户故事1（推荐引擎）
   - 开发人员B：用户故事2（图表组件）
   - 开发人员C：用户故事4（导出功能）
3. 故事独立完成并集成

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

**总任务数**: 104
**测试任务数**: 19（根据宪法要求）
**并行机会**: 42个任务标记为[P]

**每个用户故事的任务数**:
- 设置阶段: 5个任务
- 基础设施阶段: 8个任务
- 用户故事1（P1 - 推荐）: 19个任务（6个测试 + 13个实施）
- 用户故事2（P2 - 切换）: 18个任务（4个测试 + 14个实施）
- 用户故事3（P3 - 交互）: 16个任务（3个测试 + 13个实施）
- 用户故事4（P4 - 导出）: 17个任务（3个测试 + 14个实施）
- 用户故事5（P5 - 配置）: 12个任务（2个测试 + 10个实施）
- 优化阶段: 9个任务

**建议的MVP范围**: 
- 第1阶段（设置）+ 第2阶段（基础设施）+ 第3阶段（用户故事1）
- 总计：32个任务
- 预计完成时间：3-5个工作日（单人）或1-2天（团队）

**覆盖率目标**:
- 后端推荐引擎服务：95%+（关键业务逻辑）
- 后端整体：80%+
- 前端组件：70%+

**独立测试标准**（每个用户故事）:
- ✅ US1: 执行查询 → 看到推荐图表类型和理由
- ✅ US2: 点击切换器 → 图表类型改变
- ✅ US3: 悬停图表 → 显示详细数值
- ✅ US4: 点击导出 → 下载文件
- ✅ US5: 打开配置 → 更改设置 → 图表更新

所有任务遵循严格的检查清单格式，包含任务ID、并行标记、用户故事标签和确切的文件路径。准备好开始实施！🚀

