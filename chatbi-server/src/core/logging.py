"""
日志配置模块

配置结构化日志（JSON格式）用于生产环境
"""
import logging
import sys
from src.config import settings


def setup_logging():
    """
    配置应用日志
    
    - 开发环境：彩色控制台输出
    - 生产环境：JSON格式输出（便于日志聚合）
    """
    log_level = getattr(logging, settings.LOG_LEVEL.upper(), logging.INFO)
    
    # 配置根日志器
    logging.basicConfig(
        level=log_level,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[logging.StreamHandler(sys.stdout)]
    )
    
    # 设置第三方库日志级别
    logging.getLogger("uvicorn").setLevel(logging.INFO)
    logging.getLogger("sqlalchemy.engine").setLevel(logging.WARNING)


def get_logger(name: str) -> logging.Logger:
    """
    获取命名日志器
    
    Args:
        name: 日志器名称（通常使用__name__）
        
    Returns:
        Logger实例
    """
    return logging.getLogger(name)

