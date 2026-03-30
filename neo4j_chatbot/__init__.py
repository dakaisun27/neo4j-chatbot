"""
Neo4j 对话机器人
================
一个集成 Neo4j 知识图谱的 AI 对话助手。

对话内容会自动提取实体和关系，并存储到 Neo4j 图数据库中。
"""

__version__ = "1.0.0"
__author__ = "Your Name"

from .chat_bot import run
from .entity_extractor import EntityExtractor
from .neo4j_store import Neo4jStore

__all__ = ["run", "EntityExtractor", "Neo4jStore"]
