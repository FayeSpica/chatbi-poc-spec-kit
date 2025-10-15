"""
ChatBI Server - FastAPI应用入口

提供自然语言转SQL查询的RESTful API服务
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from src.config import settings
from src.core.logging import setup_logging

# 设置日志
setup_logging()

# 创建FastAPI应用
app = FastAPI(
    title="ChatBI API",
    description="自然语言转SQL查询系统",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# 配置CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
async def root():
    """根端点"""
    return {
        "name": "ChatBI API",
        "version": "1.0.0",
        "status": "running"
    }


@app.get("/health")
async def health_check():
    """健康检查端点"""
    return {"status": "healthy"}


# 路由注册
from src.api import auth, users, query, databases, semantic, history

app.include_router(auth.router, prefix="/api/v1")
app.include_router(users.router, prefix="/api/v1")
app.include_router(query.router, prefix="/api/v1")
app.include_router(databases.router, prefix="/api/v1")
app.include_router(semantic.router, prefix="/api/v1")
app.include_router(history.router, prefix="/api/v1")

