# ChatBI 可视化 API 契约

本目录包含查询结果可视化功能的API扩展规范。

## 文件说明

### visualization-api.yaml

OpenAPI 3.0规范，定义可视化相关的API端点、请求/响应模式。

## API端点总览

### 可视化推荐 (`/query/{query_id}/visualization`)
- `POST /query/{query_id}/visualization/recommend` - 获取图表推荐
- `GET /query/{query_id}/visualization` - 获取可视化元数据
- `POST /query/{query_id}/visualization` - 创建/更新可视化配置
- `POST /query/{query_id}/visualization/export` - 导出图表/数据

### 用户偏好 (`/users/me/visualization`)
- `GET /users/me/visualization/preferences` - 获取用户偏好
- `PUT /users/me/visualization/preferences` - 更新用户偏好

## 使用示例

### 1. 获取图表推荐

```bash
curl -X POST http://localhost:8000/api/v1/query/{query_id}/visualization/recommend \
  -H "Authorization: Bearer <token>"
```

响应：
```json
{
  "chart_type": "line",
  "confidence": 0.9,
  "reason": "检测到时间序列数据，折线图可展示趋势变化",
  "alternative_types": ["area", "bar"],
  "data_profile": {
    "field_count": 3,
    "row_count": 150,
    "field_types": {
      "date": "datetime",
      "sales": "numeric",
      "region": "category"
    },
    "datetime_fields": ["date"],
    "numeric_fields": ["sales"]
  }
}
```

### 2. 更新用户选择的图表类型

```bash
curl -X POST http://localhost:8000/api/v1/query/{query_id}/visualization \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{
    "selected_chart_type": "bar",
    "custom_config": {
      "title": "各区域销售额",
      "color_scheme": "business_blue",
      "legend_position": "bottom"
    }
  }'
```

### 3. 导出为Excel

```bash
curl -X POST http://localhost:8000/api/v1/query/{query_id}/visualization/export \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{"format": "excel", "include_chart": true}' \
  --output 销售数据.xlsx
```

## 图表类型

支持的图表类型：
- `table` - 表格
- `line` - 折线图
- `bar` - 垂直柱状图
- `horizontal_bar` - 水平条形图
- `pie` - 饼图
- `scatter` - 散点图
- `grouped_bar` - 分组柱状图
- `area` - 面积图

## 颜色方案

预定义颜色方案：
- `business_blue` - 商务蓝（默认）
- `warm` - 暖色调
- `cool` - 冷色调
- `high_contrast` - 高对比度

## 版本控制

API版本通过URL路径控制：`/api/v1/...`

**版本策略**:
- v1: 初始版本
- 向后兼容的变更在同一版本内
- 破坏性变更创建新版本

