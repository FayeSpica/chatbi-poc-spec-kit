"""Alembic迁移环境配置"""
from logging.config import fileConfig
from sqlalchemy import engine_from_config, pool
from alembic import context
import os
import sys

# 添加src目录到Python路径
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from src.config import settings
from src.core.database import Base
# 导入所有模型以确保Alembic能检测到它们
from src.models.user import User
from src.models.database_connection import DatabaseConnection
from src.models.semantic_entity import SemanticEntity
from src.models.query_session import QuerySession
from src.models.query_record import QueryRecord

# Alembic Config对象
config = context.config

# 解释配置文件进行Python日志记录
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# 设置SQLAlchemy URL
config.set_main_option("sqlalchemy.url", settings.DATABASE_URL)

# 目标元数据
target_metadata = Base.metadata


def run_migrations_offline() -> None:
    """以'离线'模式运行迁移"""
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    """以'在线'模式运行迁移"""
    connectable = engine_from_config(
        config.get_section(config.config_ini_section),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(
            connection=connection, 
            target_metadata=target_metadata
        )

        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()

