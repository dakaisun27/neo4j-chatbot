"""
Neo4j 存储模块 (neo4j_store.py)
================================
封装所有对 Neo4j 数据库的读写操作。

图数据模型
----------
节点 (Node)
  - 标签: Entity
  - 属性:
      name (str): 实体名称，唯一键
      type (str): 实体类型（人物/地点/组织/事件/概念/时间/物品）

关系 (Relationship)
  - 类型: RELATES
  - 属性:
      relation (str): 关系描述
      source_text (str): 产生该关系的原始对话片段

使用 MERGE 语句保证幂等性：重复存储同一实体或关系时不会产生重复数据。
"""

from __future__ import annotations

from typing import List, Dict

from neo4j import GraphDatabase, Driver
from neo4j.exceptions import ServiceUnavailable

from config import NEO4J_URI, NEO4J_USER, NEO4J_PASSWORD


class Neo4jStore:
    """
    Neo4j 知识图谱存储接口。

    推荐以上下文管理器方式使用，确保连接被正确关闭：

    .. code-block:: python

        with Neo4jStore() as store:
            store.save(entities, relations, text)
    """

    def __init__(
        self,
        uri: str = NEO4J_URI,
        user: str = NEO4J_USER,
        password: str = NEO4J_PASSWORD,
    ) -> None:
        """
        初始化数据库连接。

        Parameters
        ----------
        uri : str
            Bolt 连接地址，默认读取 config.NEO4J_URI。
        user : str
            数据库用户名。
        password : str
            数据库密码。

        Raises
        ------
        ServiceUnavailable
            当 Neo4j 实例不可达时抛出。
        """
        self._driver: Driver = GraphDatabase.driver(uri, auth=(user, password))

    # ------------------------------------------------------------------
    # 上下文管理器支持
    # ------------------------------------------------------------------

    def __enter__(self) -> "Neo4jStore":
        return self

    def __exit__(self, *_) -> None:
        self.close()

    def close(self) -> None:
        """显式关闭连接，释放底层资源。"""
        self._driver.close()

    # ------------------------------------------------------------------
    # 写操作
    # ------------------------------------------------------------------

    def save(
        self,
        entities: List[Dict],
        relations: List[Dict],
        source_text: str,
    ) -> None:
        """
        将实体列表和关系列表持久化到 Neo4j。

        Parameters
        ----------
        entities : list of dict
            每个元素格式为 ``{"name": str, "type": str}``。
        relations : list of dict
            每个元素格式为 ``{"source": str, "target": str, "relation": str}``。
        source_text : str
            产生这些实体关系的原始对话内容，作为元数据附加到关系属性上。

        Notes
        -----
        - 使用 MERGE 确保幂等：同一实体或关系不会重复创建。
        - 关系两端的实体必须已在 entities 中，否则 MATCH 将跳过该关系。
        """
        with self._driver.session() as session:
            # 1. 批量写入实体节点
            for entity in entities:
                session.run(
                    """
                    MERGE (e:Entity {name: $name})
                    SET e.type = $type
                    """,
                    name=entity["name"],
                    type=entity.get("type", "未知"),
                )

            # 2. 批量写入关系（两端节点不存在时跳过）
            for rel in relations:
                session.run(
                    """
                    MATCH (a:Entity {name: $source})
                    MATCH (b:Entity {name: $target})
                    MERGE (a)-[r:RELATES {relation: $relation}]->(b)
                    SET r.source_text = $source_text
                    """,
                    source=rel["source"],
                    target=rel["target"],
                    relation=rel["relation"],
                    source_text=source_text,
                )

    # ------------------------------------------------------------------
    # 读操作
    # ------------------------------------------------------------------

    def search_entities(self, keyword: str, limit: int = 20) -> List[Dict]:
        """
        按关键词模糊搜索实体节点。

        Parameters
        ----------
        keyword : str
            用于 CONTAINS 匹配的关键词。
        limit : int
            返回结果数上限，默认 20。

        Returns
        -------
        list of dict
            每个元素格式为 ``{"name": str, "type": str}``。
        """
        with self._driver.session() as session:
            result = session.run(
                """
                MATCH (e:Entity)
                WHERE e.name CONTAINS $kw
                RETURN e.name AS name, e.type AS type
                LIMIT $limit
                """,
                kw=keyword,
                limit=limit,
            )
            return [{"name": r["name"], "type": r["type"]} for r in result]

    def get_relations(self, entity_name: str, limit: int = 20) -> List[Dict]:
        """
        获取指定实体的所有关系（出边 + 入边）。

        Parameters
        ----------
        entity_name : str
            精确匹配的实体名称。
        limit : int
            返回结果数上限，默认 20。

        Returns
        -------
        list of dict
            每个元素格式为 ``{"from": str, "relation": str, "to": str}``。
        """
        with self._driver.session() as session:
            result = session.run(
                """
                MATCH (a:Entity {name: $name})-[r:RELATES]->(b:Entity)
                RETURN a.name AS from, r.relation AS relation, b.name AS to
                UNION
                MATCH (a:Entity)-[r:RELATES]->(b:Entity {name: $name})
                RETURN a.name AS from, r.relation AS relation, b.name AS to
                LIMIT $limit
                """,
                name=entity_name,
                limit=limit,
            )
            return [
                {"from": r["from"], "relation": r["relation"], "to": r["to"]}
                for r in result
            ]

    def get_stats(self) -> Dict:
        """
        返回图数据库的基本统计信息。

        Returns
        -------
        dict
            包含 ``entity_count`` 和 ``relation_count`` 两个键。
        """
        with self._driver.session() as session:
            entity_count = session.run(
                "MATCH (e:Entity) RETURN count(e) AS cnt"
            ).single()["cnt"]
            relation_count = session.run(
                "MATCH ()-[r:RELATES]->() RETURN count(r) AS cnt"
            ).single()["cnt"]
        return {"entity_count": entity_count, "relation_count": relation_count}

    def get_all_entities(self, limit: int = 100) -> List[Dict]:
        """
        获取所有实体节点。

        Parameters
        ----------
        limit : int
            返回结果数上限，默认 100。

        Returns
        -------
        list of dict
            每个元素格式为 ``{"name": str, "type": str}``。
        """
        with self._driver.session() as session:
            result = session.run(
                """
                MATCH (e:Entity)
                RETURN e.name AS name, e.type AS type
                ORDER BY e.name
                LIMIT $limit
                """,
                limit=limit,
            )
            return [{"name": r["name"], "type": r["type"]} for r in result]

    def get_all_relations(self, limit: int = 100) -> List[Dict]:
        """
        获取所有关系。

        Parameters
        ----------
        limit : int
            返回结果数上限，默认 100。

        Returns
        -------
        list of dict
            每个元素格式为 ``{"from": str, "relation": str, "to": str, "source_text": str}``。
        """
        with self._driver.session() as session:
            result = session.run(
                """
                MATCH (a:Entity)-[r:RELATES]->(b:Entity)
                RETURN a.name AS from, r.relation AS relation,
                       b.name AS to, r.source_text AS source_text
                ORDER BY a.name
                LIMIT $limit
                """,
                limit=limit,
            )
            return [
                {
                    "from": r["from"],
                    "relation": r["relation"],
                    "to": r["to"],
                    "source_text": r["source_text"],
                }
                for r in result
            ]

