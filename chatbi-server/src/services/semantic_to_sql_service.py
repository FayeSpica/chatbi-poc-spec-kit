"""
语义SQL到可执行SQL转换服务

将语义查询DSL转换为具体的数据库SQL语句
"""
from typing import Dict, Any
from src.core.logging import get_logger

logger = get_logger(__name__)


class SemanticToSQLService:
    """语义SQL到SQL转换服务"""
    
    def convert(
        self,
        semantic_query: Dict[str, Any],
        database_name: str = None,
        schema_mapping: Dict[str, Any] = None
    ) -> str:
        """
        将语义查询转换为SQL
        
        Args:
            semantic_query: 语义查询DSL
            database_name: 数据库名称
            schema_mapping: 模式映射（语义模型）
            
        Returns:
            可执行的SQL语句
        """
        # 记录语义查询
        logger.info(f"语义查询: {semantic_query}")
        
        # 提取关键信息
        entities = semantic_query.get("entities", [])
        attributes = semantic_query.get("attributes", [])
        aggregations = semantic_query.get("aggregations", [])
        filters = semantic_query.get("filters", [])
        group_by = semantic_query.get("group_by", [])
        
        # 验证必需字段
        if not entities:
            logger.error(f"语义查询缺少entities字段: {semantic_query}")
            raise ValueError("无法确定查询的表，请重新描述问题")
        
        # 构建SELECT子句
        select_parts = []
        if aggregations:
            for agg in aggregations:
                func = agg.get("function", "COUNT")
                attr = agg.get("attribute", "*")
                alias = agg.get("alias", attr)
                # 处理中文字段名，添加反引号
                select_parts.append(f"{func}(`{attr}`) AS `{alias}`")
        elif attributes:
            # 添加反引号处理中文字段
            select_parts = [f"`{attr}`" for attr in attributes]
        else:
            select_parts = ["*"]
        
        # 构建FROM子句（添加反引号处理中文表名）
        from_clause = f"`{entities[0]}`"
        
        # 组装SQL
        sql = f"SELECT {', '.join(select_parts)} FROM {from_clause}"
        
        # 添加WHERE条件
        if filters:
            where_parts = []
            for f in filters:
                field = f.get("field", "")
                operator = f.get("operator", "=")
                value = f.get("value", "")
                where_parts.append(f"`{field}` {operator} '{value}'")
            if where_parts:
                sql += f" WHERE {' AND '.join(where_parts)}"
        
        # 添加GROUP BY
        if group_by:
            group_fields = [f"`{field}`" for field in group_by]
            sql += f" GROUP BY {', '.join(group_fields)}"
        
        logger.info(f"生成SQL: {sql}")
        return sql

