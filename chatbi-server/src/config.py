"""
配置管理模块

使用Pydantic Settings管理环境变量和应用配置
"""
from typing import List
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """应用配置"""
    
    # 数据库配置
    DATABASE_URL: str = "mysql+pymysql://chatbi:chatbipassword@localhost:3306/chatbi"
    
    # Redis配置
    REDIS_URL: str = "redis://localhost:6379/0"
    
    # Ollama配置
    OLLAMA_URL: str = "http://localhost:11434"
    OLLAMA_MODEL: str = "codellama:7b-instruct"
    
    # JWT配置
    JWT_SECRET_KEY: str = "your-secret-key-change-in-production"
    JWT_ALGORITHM: str = "HS256"
    JWT_ACCESS_TOKEN_EXPIRE_MINUTES: int = 1440  # 24小时
    JWT_REFRESH_TOKEN_EXPIRE_DAYS: int = 7
    
    # 加密配置（Fernet密钥，32字节base64编码）
    ENCRYPTION_KEY: str = "PdeuGD8nb4CM8d1GXs4NVpv_RGo83NjtuTCQtXq7moo="
    
    # 应用配置
    LOG_LEVEL: str = "INFO"
    QUERY_TIMEOUT_SECONDS: int = 30
    MAX_QUERY_RESULT_ROWS: int = 10000
    SESSION_EXPIRE_HOURS: int = 2
    MAX_CONVERSATION_TURNS: int = 10
    
    # CORS配置
    CORS_ORIGINS: List[str] = ["http://localhost:3000", "http://localhost:5173"]
    
    class Config:
        env_file = ".env"
        case_sensitive = True


# 全局配置实例
settings = Settings()

