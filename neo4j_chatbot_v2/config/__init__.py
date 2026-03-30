"""
配置模块
========
集中管理所有配置项。
"""

from .settings import (
    # LLM 配置
    API_KEY,
    BASE_URL,
    CHAT_MODEL,
    EXTRACT_MODEL,
    EXTRACT_TEMPERATURE,
    EXTRACT_PROMPT_TEMPLATE,

    # Neo4j 配置
    NEO4J_URI,
    NEO4J_USER,
    NEO4J_PASSWORD,
)

__all__ = [
    'API_KEY',
    'BASE_URL',
    'CHAT_MODEL',
    'EXTRACT_MODEL',
    'EXTRACT_TEMPERATURE',
    'EXTRACT_PROMPT_TEMPLATE',
    'NEO4J_URI',
    'NEO4J_USER',
    'NEO4J_PASSWORD',
]
