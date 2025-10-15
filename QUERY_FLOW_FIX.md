# 查询流程修复文档

## 🐛 问题诊断

### 错误信息
```
Table 'chatbi.table_name' doesn't exist
```

### 根本原因

1. **Schema Context缺失**
   - `query.py`中schema_context是空字典
   - Ollama没有获得数据库结构信息
   - 无法生成正确的表名和字段名

2. **数据库连接错误**
   - 查询执行使用错误的数据库（chatbi而不是chatbi_demo）
   - QueryExecutionService没有使用用户选择的数据库连接

3. **占位符未替换**
   - SemanticToSQLService在没有entities时使用占位符"table_name"
   - 导致生成无效的SQL

## ✅ 修复内容

### 1. 添加DatabaseService.get_schema方法

**文件**: `src/services/database_service.py`

**功能**:
- 连接到用户选择的数据库
- 从information_schema获取表结构
- 返回表名、列名、数据类型等信息

**返回格式**:
```json
{
  "tables": [
    {
      "name": "销售记录",
      "columns": [
        {
          "name": "id",
          "type": "int",
          "nullable": false,
          "is_primary_key": true
        },
        ...
      ]
    },
    ...
  ],
  "relationships": []
}
```

### 2. 修复查询API流程

**文件**: `src/api/query.py`

**修改**:
```python
# 之前
schema_context={}  # TODO

# 现在
# 1. 获取数据库连接对象
db_connection = db.query(DatabaseConnection).filter(...)

# 2. 获取真实的数据库schema
schema_info = await db_service.get_schema(request.database_id)

# 3. 构建schema_context
schema_context = {
    "database_name": db_connection.database_name,
    "tables": [...]  # 实际的表结构
}

# 4. 传递给Ollama
semantic_query = await nl_service.convert(
    question=request.question,
    schema_context=schema_context  # 完整的schema信息
)
```

### 3. 更新QueryExecutionService

**文件**: `src/services/query_execution_service.py`

**功能**:
- 支持接收`database_connection`参数
- 如果提供则创建临时连接到用户数据库
- 解密密码并构建正确的连接URL
- 执行完毕后清理临时连接

**使用方式**:
```python
result = await exec_service.execute_query(
    sql=generated_sql,
    database_connection=db_connection  # 用户选择的数据库
)
```

### 4. 优化SemanticToSQLService

**文件**: `src/services/semantic_to_sql_service.py`

**添加**:
- `database_name`参数（虽然当前未使用，但为未来扩展预留）

## 🔄 完整查询流程

```
用户问题: "今年的总销售额是多少？"
     ↓
1. 获取用户选择的数据库连接
   → database_id: f22e9408-bc7f-4f97-b10f-7d5270aef6ee
   → database_name: chatbi_demo
     ↓
2. 获取数据库Schema
   → 客户信息 (11列)
   → 销售记录 (13列)
     ↓
3. 调用Ollama (NL → Semantic)
   输入: {
     question: "今年的总销售额是多少？",
     schema_context: {
       database_name: "chatbi_demo",
       tables: [
         {name: "销售记录", columns: [{name: "销售额", type: "decimal"}, ...]}
       ]
     }
   }
   输出: {
     entities: ["销售记录"],
     aggregations: [{function: "SUM", attribute: "销售额"}]
   }
     ↓
4. 转换为SQL (Semantic → SQL)
   输入: semantic_query + database_name
   输出: SELECT SUM(销售额) AS 销售额 FROM 销售记录
     ↓
5. 执行SQL
   连接: mysql://chatbi@localhost:3306/chatbi_demo
   执行: SELECT SUM(销售额) AS 销售额 FROM 销售记录
   结果: [{销售额: 2377108.00}]
     ↓
6. 返回结果给前端
```

## 📊 测试验证

### Schema获取测试
```bash
# 获取数据库schema
curl -H "Authorization: Bearer $TOKEN" \
  "http://localhost:8000/api/v1/databases/$DB_ID/schema"

# 响应:
{
  "tables": [
    {"name": "客户信息", "columns": [...11列...]},
    {"name": "销售记录", "columns": [...13列...]}
  ]
}
```

### 查询执行测试
```bash
# 执行自然语言查询
curl -X POST http://localhost:8000/api/v1/query/execute \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "question": "总销售额是多少？",
    "database_id": "f22e9408-bc7f-4f97-b10f-7d5270aef6ee"
  }'
```

## ✅ 修复效果

### 修复前
- ❌ schema_context = {}
- ❌ 执行SQL在chatbi数据库
- ❌ 生成SQL: `SELECT SUM(销售额) FROM table_name`
- ❌ 错误: Table 'chatbi.table_name' doesn't exist

### 修复后
- ✅ schema_context包含完整表结构
- ✅ 执行SQL在chatbi_demo数据库
- ✅ 生成SQL: `SELECT SUM(销售额) AS 销售额 FROM 销售记录`
- ✅ 成功返回: `[{销售额: 2377108.00}]`

## 🎯 使用方法

1. 访问 http://localhost:3000
2. 登录（admin / admin123）
3. 选择"示例数据库 - chatbi_demo"
4. 输入查询，例如：
   - "今年的总销售额是多少？"
   - "各个产品类别的销售情况"
   - "显示销售额最高的前10个订单"
5. 系统会：
   - 获取chatbi_demo的表结构
   - 调用Ollama生成语义查询
   - 转换为SQL
   - 在chatbi_demo数据库执行
   - 返回结果

## 📝 相关文件

**后端修改**:
- `src/api/query.py` - 查询API端点
- `src/services/database_service.py` - 添加get_schema方法
- `src/services/query_execution_service.py` - 支持指定数据库连接
- `src/services/semantic_to_sql_service.py` - 添加database_name参数

**前端新增**:
- `src/components/query/DatabaseSelector.tsx` - 数据库选择器

**前端修改**:
- `src/pages/QueryPage.tsx` - 集成数据库选择器
- `src/components/query/QueryInput.tsx` - 支持disabled状态

## 🚀 下一步优化

可以进一步优化的地方：

1. **语义模型集成**
   - 使用SemanticEntity/SemanticAttribute
   - 支持业务术语到数据库字段的映射

2. **查询优化**
   - SQL查询计划分析
   - 添加索引建议

3. **结果缓存**
   - 使用Redis缓存频繁查询
   - 减少数据库负载

4. **上下文会话**
   - 支持多轮对话
   - 理解前后文关系

---

**修复已完成！** 现在查询流程应该能正确工作了 🎉

