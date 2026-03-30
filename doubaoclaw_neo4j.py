import os
import json
from openai import OpenAI
from neo4j import GraphDatabase

# ========== 配置部分 ==========
API_KEY = "3f09b010-205f-4ad2-9ed8-f088574bbed8"
BASE_URL = "https://ark.cn-beijing.volces.com/api/v3"
MODEL = "doubao-seed-2-0-code-preview-260215"

NEO4J_URI = "bolt://localhost:7687"
NEO4J_USER = "neo4j"
NEO4J_PASSWORD = "password"  # <-- 替换为你的Neo4j密码
# =============================

EXTRACT_PROMPT = """你是一个知识图谱提取专家。请从以下对话内容中提取实体和关系，以JSON格式返回。

规则：
- entities: 实体列表，每个实体有 name(名称) 和 type(类型，如：人物/地点/事件/概念/组织/时间/物品)
- relations: 关系列表，每个关系有 source(源实体名), target(目标实体名), relation(关系描述)
- 只提取明确提到的实体和关系，不要推断
- 如果没有明显实体关系，返回空列表

对话内容：
{text}

请只返回JSON，不要其他内容：
{{"entities": [...], "relations": [...]}}"""


class Neo4jStore:
    def __init__(self, uri, user, password):
        self.driver = GraphDatabase.driver(uri, auth=(user, password))

    def close(self):
        self.driver.close()

    def save_entities_and_relations(self, entities, relations, source_text):
        with self.driver.session() as session:
            # 保存实体节点
            for entity in entities:
                session.run(
                    "MERGE (e:Entity {name: $name}) "
                    "SET e.type = $type",
                    name=entity["name"], type=entity.get("type", "未知")
                )
            # 保存关系
            for rel in relations:
                session.run(
                    "MATCH (a:Entity {name: $source}), (b:Entity {name: $target}) "
                    "MERGE (a)-[r:RELATES {relation: $relation}]->(b) "
                    "SET r.source_text = $text",
                    source=rel["source"], target=rel["target"],
                    relation=rel["relation"], text=source_text
                )

    def query_entities(self, name_keyword):
        with self.driver.session() as session:
            result = session.run(
                "MATCH (e:Entity) WHERE e.name CONTAINS $kw RETURN e.name, e.type LIMIT 20",
                kw=name_keyword
            )
            return [{"name": r["e.name"], "type": r["e.type"]} for r in result]

    def query_relations(self, entity_name):
        with self.driver.session() as session:
            result = session.run(
                "MATCH (a:Entity {name: $name})-[r]->(b:Entity) "
                "RETURN a.name, r.relation, b.name "
                "UNION "
                "MATCH (a:Entity)-[r]->(b:Entity {name: $name}) "
                "RETURN a.name, r.relation, b.name LIMIT 20",
                name=entity_name
            )
            return [{"from": r["a.name"], "relation": r["r.relation"], "to": r["b.name"]} for r in result]


def extract_entities_relations(client, text):
    """使用LLM提取实体和关系"""
    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {"role": "system", "content": "你是知识图谱提取专家，只返回JSON格式结果。"},
                {"role": "user", "content": EXTRACT_PROMPT.format(text=text)}
            ],
            temperature=0.1
        )
        result_text = response.choices[0].message.content.strip()
        # 尝试提取JSON
        if "```json" in result_text:
            result_text = result_text.split("```json")[1].split("```")[0].strip()
        elif "```" in result_text:
            result_text = result_text.split("```")[1].split("```")[0].strip()

        data = json.loads(result_text)
        return data.get("entities", []), data.get("relations", [])
    except Exception as e:
        print(f"[提取失败] {e}")
        return [], []


def main():
    client = OpenAI(base_url=BASE_URL, api_key=API_KEY)
    neo4j_store = Neo4jStore(NEO4J_URI, NEO4J_USER, NEO4J_PASSWORD)

    messages = [
        {"role": "system", "content": "你是一个乐于助人的AI助手。请用简洁、友好的语言回答用户的问题。"}
    ]

    print("欢迎来到AI对话助手 + Neo4j知识图谱！")
    print("你的对话内容会自动提取实体关系并存入Neo4j。")
    print("特殊命令：")
    print("  - 查询实体 <关键词>")
    print("  - 查询关系 <实体名>")
    print("  - exit/quit 退出\n")

    try:
        while True:
            user_input = input("你: ").strip()

            if user_input.lower() in ['exit', 'quit', '退出']:
                print("AI助手: 再见！")
                break

            if not user_input:
                continue

            # 查询实体命令
            if user_input.startswith("查询实体"):
                keyword = user_input.replace("查询实体", "").strip()
                entities = neo4j_store.query_entities(keyword)
                if entities:
                    print(f"AI助手: 找到 {len(entities)} 个实体：")
                    for e in entities:
                        print(f"  - {e['name']} ({e['type']})")
                else:
                    print("AI助手: 未找到相关实体。")
                print()
                continue

            # 查询关系命令
            if user_input.startswith("查询关系"):
                entity_name = user_input.replace("查询关系", "").strip()
                relations = neo4j_store.query_relations(entity_name)
                if relations:
                    print(f"AI助手: 找到 {len(relations)} 个关系：")
                    for r in relations:
                        print(f"  - {r['from']} --[{r['relation']}]--> {r['to']}")
                else:
                    print("AI助手: 未找到相关关系。")
                print()
                continue

            # 正常对话流程
            messages.append({"role": "user", "content": user_input})

            try:
                # 调用AI获取回复
                response = client.chat.completions.create(model=MODEL, messages=messages)
                ai_response = response.choices[0].message.content
                print(f"AI助手: {ai_response}\n")
                messages.append({"role": "assistant", "content": ai_response})

                # 提取实体和关系
                conversation_text = f"用户: {user_input}\nAI: {ai_response}"
                entities, relations = extract_entities_relations(client, conversation_text)

                if entities or relations:
                    neo4j_store.save_entities_and_relations(entities, relations, conversation_text)
                    print(f"[已存储] {len(entities)}个实体, {len(relations)}个关系\n")

            except Exception as e:
                print(f"AI助手: 抱歉，出现错误: {e}\n")

    finally:
        neo4j_store.close()


if __name__ == "__main__":
    main()
