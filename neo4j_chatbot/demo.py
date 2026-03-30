"""
功能演示脚本 (demo.py)
======================
演示 /记录 命令的使用方式。
"""

import sys
import io

if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')


def main():
    print("=" * 60)
    print("Neo4j 对话机器人 - 功能演示")
    print("=" * 60)
    print()

    from neo4j_store import Neo4jStore
    from entity_extractor import EntityExtractor

    extractor = EntityExtractor()

    print("演示 1: 普通对话（不存储）")
    print("-" * 60)
    print("你: 今天天气真好")
    print("AI助手: [正常回复，不会存入知识图谱]")
    print()

    print("演示 2: 使用 /记录 命令存储知识")
    print("-" * 60)

    test_records = [
        "张三是一名软件工程师，在北京的字节跳动工作",
        "李四是张三的同事，负责前端开发",
        "王五毕业于清华大学计算机系，现在在腾讯工作",
    ]

    with Neo4jStore() as store:
        for i, content in enumerate(test_records, 1):
            print(f"\n你: /记录 {content}")
            entities, relations = extractor.extract(content)

            if entities or relations:
                store.save(entities, relations, content)
                print(f"AI助手: 已记录！提取到 {len(entities)} 个实体，{len(relations)} 条关系")
                if entities:
                    print("  实体:", ", ".join([f"{e['name']}[{e['type']}]" for e in entities]))
                if relations:
                    print("  关系:", ", ".join([f"{r['source']}->{r['target']}" for r in relations]))
            else:
                print("AI助手: 未能提取到实体或关系")

        print("\n" + "=" * 60)
        print("演示 3: 使用 /提取记录 查看图谱内容")
        print("-" * 60)

        print("\n你: /提取记录 10")
        entities = store.get_all_entities(limit=10)
        relations = store.get_all_relations(limit=10)

        print(f"AI助手: 从图谱中提取到 {len(entities)} 个实体，{len(relations)} 条关系\n")

        if entities:
            print("【实体列表】")
            entity_by_type = {}
            for e in entities:
                etype = e['type']
                if etype not in entity_by_type:
                    entity_by_type[etype] = []
                entity_by_type[etype].append(e['name'])

            for etype, names in sorted(entity_by_type.items()):
                print(f"  {etype}: {', '.join(names)}")
            print()

        if relations:
            print("【关系列表】")
            for i, r in enumerate(relations[:5], 1):  # 只显示前5条
                print(f"  {i}. {r['from']} --[{r['relation']}]--> {r['to']}")
            if len(relations) > 5:
                print(f"  ... 还有 {len(relations) - 5} 条关系")
            print()

        print("=" * 60)
        print("演示 4: 在 Neo4j Browser 中查询")
        print("-" * 60)
        print("\n访问 http://localhost:7474 可以使用 Cypher 查询：")
        print()
        print("// 查看所有实体")
        print("MATCH (e:Entity) RETURN e LIMIT 25")
        print()
        print("// 查看所有关系")
        print("MATCH (a)-[r]->(b) RETURN a, r, b LIMIT 25")
        print()
        print("// 查找特定实体的关系网络")
        print("MATCH (e:Entity {name: '张三'})-[r*1..2]-(other)")
        print("RETURN e, r, other")

    print("\n" + "=" * 60)
    print("演示完成！")
    print("\n运行主程序: python -X utf8 main.py")
    print("或直接运行: python -X utf8 chat_bot.py")
    print("=" * 60)


if __name__ == "__main__":
    main()
