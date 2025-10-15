"""
自然语言到语义SQL转换服务

使用Ollama将自然语言问题转换为语义查询DSL
"""
from typing import Dict, Any
from src.core.ollama_client import OllamaClient
from src.core.logging import get_logger
import json

logger = get_logger(__name__)


class NLToSemanticService:
    """自然语言到语义SQL转换服务"""
    
    def __init__(self, ollama_client: OllamaClient):
        self.ollama_client = ollama_client
    
    async def convert(
        self,
        question: str,
        schema_context: Dict[str, Any],
        semantic_models: Dict[str, Any] = None
    ) -> Dict[str, Any]:
        """
        将自然语言问题转换为语义查询
        
        Args:
            question: 用户的自然语言问题
            schema_context: 数据库模式上下文
            semantic_models: 语义模型映射（可选）
            
        Returns:
            语义查询DSL（YAML/JSON格式）
        """
        # 构建提示
        prompt = self._build_prompt(question, schema_context, semantic_models)
        
        # 调用Ollama生成语义查询
        response = await self.ollama_client.generate(
            prompt=prompt,
            system="你是一个数据库查询专家。只输出JSON，不要任何解释文字。",
            temperature=0.1
        )
        
        logger.info(f"Ollama原始响应: {response[:500]}")
        
        # 解析响应 - 尝试提取JSON
        try:
            # 尝试直接解析
            semantic_query = json.loads(response)
            logger.info(f"成功转换问题: {question}")
            logger.info(f"语义查询: {semantic_query}")
            return semantic_query
        except json.JSONDecodeError:
            # 尝试从响应中提取JSON部分
            logger.warning(f"直接解析失败，尝试提取JSON...")
            
            # 查找```json ... ```块
            import re
            json_match = re.search(r'```(?:json)?\s*(\{.*?\})\s*```', response, re.DOTALL)
            if json_match:
                try:
                    semantic_query = json.loads(json_match.group(1))
                    logger.info(f"从markdown代码块提取JSON成功")
                    return semantic_query
                except:
                    pass
            
            # 查找第一个完整的JSON对象
            json_match = re.search(r'\{[^{}]*(?:\{[^{}]*\}[^{}]*)*\}', response, re.DOTALL)
            if json_match:
                try:
                    semantic_query = json.loads(json_match.group(0))
                    logger.info(f"从文本提取JSON成功")
                    return semantic_query
                except:
                    pass
            
            logger.error(f"无法解析语义查询响应: {response}")
            raise ValueError(f"Ollama返回了无效的JSON格式。请简化问题重试。")
    
    def _build_prompt(
        self,
        question: str,
        schema_context: Dict,
        semantic_models: Dict = None
    ) -> str:
        """构建Ollama提示"""
        
        # 提取所有可用的表名
        available_tables = [t["name"] for t in schema_context.get("tables", [])]
        
        # 构建表和列的详细信息
        tables_desc = []
        for table in schema_context.get("tables", []):
            columns = [col["name"] for col in table.get("columns", [])]
            tables_desc.append(f"  - {table['name']}: {', '.join(columns[:10])}")
        
        prompt = f"""你是一个数据库查询专家。根据用户问题和数据库结构，生成语义查询JSON。

用户问题: {question}

数据库: {schema_context.get('database_name', '')}

可用的表:
{chr(10).join(tables_desc)}

要求:
1. **必须**从上述表名中选择，不要编造表名
2. **必须**使用实际存在的列名
3. 输出**纯JSON**，不要任何其他文字
4. entities必须是列表，包含确切的表名

输出JSON格式:
{{
  "entities": ["表名"],
  "attributes": ["列名1", "列名2"],
  "aggregations": [{{"function": "SUM", "attribute": "列名", "alias": "别名"}}],
  "filters": [{{"field": "列名", "operator": "=", "value": "值"}}],
  "group_by": ["列名"]
}}

示例1 - 问题: 总销售额是多少
{{
  "entities": ["销售记录"],
  "aggregations": [{{"function": "SUM", "attribute": "销售额", "alias": "总销售额"}}]
}}

示例2 - 问题: 各产品类别的销售情况
{{
  "entities": ["销售记录"],
  "attributes": ["产品类别"],
  "aggregations": [{{"function": "SUM", "attribute": "销售额", "alias": "销售额"}}],
  "group_by": ["产品类别"]
}}

现在处理问题: {question}

只输出JSON，不要其他内容:"""
        
        return prompt

