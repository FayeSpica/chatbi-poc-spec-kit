"""
NLToSemanticService单元测试

测试自然语言到语义SQL转换服务
"""
import pytest
from unittest.mock import Mock, AsyncMock
from src.services.nl_to_semantic_service import NLToSemanticService


class TestNLToSemanticService:
    """自然语言到语义SQL服务测试"""
    
    @pytest.mark.asyncio
    async def test_convert_simple_question(self):
        """测试转换简单问题"""
        # Mock Ollama客户端
        mock_ollama = Mock()
        mock_ollama.generate = AsyncMock(return_value='{"entities": ["sales"]}')
        
        service = NLToSemanticService(ollama_client=mock_ollama)
        
        result = await service.convert(
            question="显示总销售额",
            schema_context={}
        )
        
        assert result is not None
        assert "entities" in result or "semantic_query" in result
    
    @pytest.mark.asyncio
    async def test_convert_with_semantic_model(self):
        """测试使用语义模型转换"""
        # 将在实施后完善
        pass

