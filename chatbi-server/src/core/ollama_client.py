"""
Ollama客户端封装

提供与本地Ollama语言模型服务的交互接口
"""
from typing import Dict, Any, Optional
from src.config import settings
from src.core.logging import get_logger

logger = get_logger(__name__)


class OllamaClient:
    """Ollama语言模型客户端"""
    
    def __init__(self):
        """初始化Ollama客户端"""
        self.base_url = settings.OLLAMA_URL
        self.model = settings.OLLAMA_MODEL
        self._client = None
    
    @property
    def client(self):
        """延迟初始化Ollama客户端"""
        if self._client is None:
            import ollama
            self._client = ollama.Client(host=self.base_url)
        return self._client
    
    async def generate(
        self, 
        prompt: str, 
        system: Optional[str] = None,
        temperature: float = 0.1,
        max_tokens: int = 2048
    ) -> str:
        """
        生成文本响应
        
        Args:
            prompt: 用户提示
            system: 系统提示（可选）
            temperature: 温度参数（0-1，越低越确定）
            max_tokens: 最大生成token数
            
        Returns:
            模型生成的文本
        """
        try:
            logger.info(f"调用Ollama模型: {self.model}, prompt长度: {len(prompt)}")
            response = self.client.generate(
                model=self.model,
                prompt=prompt,
                system=system,
                options={
                    "temperature": temperature,
                    "num_predict": max_tokens,
                    "top_p": 0.9,
                    "top_k": 40,
                }
            )
            result = response['response']
            logger.info(f"Ollama响应成功，长度: {len(result)}")
            return result
        except Exception as e:
            logger.error(f"Ollama生成失败: {str(e)}")
            raise
    
    def check_health(self) -> bool:
        """
        检查Ollama服务健康状态
        
        Returns:
            服务是否可用
        """
        try:
            self.client.list()
            return True
        except Exception as e:
            logger.error(f"Ollama健康检查失败: {str(e)}")
            return False


# 全局Ollama客户端实例
ollama_client = OllamaClient()

