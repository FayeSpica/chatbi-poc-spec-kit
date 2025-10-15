# ChatBI UI - 前端应用

ChatBI系统的Web前端应用，基于React + TypeScript构建。

## 🏗️ 架构

- **components/** - React组件
  - auth/ - 认证相关组件
  - query/ - 查询界面组件
  - database/ - 数据库管理组件
  - semantic/ - 语义模型管理组件
  - common/ - 通用组件
- **pages/** - 页面组件（路由）
- **services/** - API客户端
- **stores/** - Zustand状态管理
- **hooks/** - 自定义React Hooks
- **types/** - TypeScript类型定义
- **utils/** - 工具函数

## 🚀 快速开始

```bash
# 安装依赖
npm install

# 启动开发服务器
npm run dev

# 访问应用
open http://localhost:3000
```

## 🧪 测试

```bash
# 运行单元测试
npm run test

# 运行E2E测试
npm run test:e2e

# 生成覆盖率报告
npm run test:coverage
```

## 🎨 开发工具

```bash
# 代码检查
npm run lint

# 代码格式化
npm run format

# TypeScript类型检查
npm run type-check

# 构建生产版本
npm run build
```

## 📦 主要依赖

- React 18 - UI框架
- TypeScript 5 - 类型系统
- Vite - 构建工具
- TanStack Query - 服务器状态管理
- Zustand - 客户端状态管理
- Tailwind CSS - 样式框架
- React Router - 路由
- Axios - HTTP客户端

查看完整依赖列表: [package.json](package.json)

## 🎯 功能页面

- `/login` - 登录页面
- `/query` - 查询界面（Reader + Admin）
- `/databases` - 数据库管理（Admin only）
- `/semantic` - 语义模型管理（Admin only）
- `/history` - 查询历史

