"""
测试脚本 (test_demo.py)
=======================
演示和测试各个模块的功能。

运行方式：
    python test_demo.py
"""

import sys
import io
from typing import List, Dict

# 修复 Windows 终端编码问题
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')


def test_neo4j_connection():
    """测试 Neo4j 连接"""
    print("=" * 60)
    print("测试 1: Neo4j 连接")
    print("=" * 60)

    try:
        from neo4j_store import Neo4jStore

        with Neo4jStore() as store:
            stats = store.get_stats()
            print(f"✓ Neo4j 连接成功")
            print(f"  当前图谱: {stats['entity_count']} 个实体, {stats['relation_count']} 条关系")
            return True
    except Exception as e:
        print(f"✗ Neo4j 连接失败: {e}")
        return False


def test_entity_extraction():
    """测试实体关系提取"""
    print("\n" + "=" * 60)
    print("测试 2: 实体关系提取")
    print("=" * 60)

    try:
        from entity_extractor import EntityExtractor

        extractor = EntityExtractor()

        test_cases = [
            "张三是一名软件工程师，他在北京的字节跳动工作",
            "李四是张三的同事，负责前端开发",
            "王五毕业于清华大学计算机系",
        ]

        for i, text in enumerate(test_cases, 1):
            print(f"\n测试用例 {i}: {text}")
            entities, relations = extractor.extract(text)

            print(f"  提取到 {len(entities)} 个实体:")
            for e in entities:
                print(f"    · {e['name']} [{e['type']}]")

            print(f"  提取到 {len(relations)} 条关系:")
            for r in relations:
                print(f"    · {r['source']} --[{r['relation']}]--> {r['target']}")

        print("\n✓ 实体提取测试完成")
        return True

    except Exception as e:
        print(f"✗ 实体提取失败: {e}")
        import traceback
        traceback.print_exc()
        return False


def test_neo4j_operations():
    """测试 Neo4j 读写操作"""
    print("\n" + "=" * 60)
    print("测试 3: Neo4j 读写操作")
    print("=" * 60)

    try:
        from neo4j_store import Neo4jStore

        with Neo4jStore() as store:
            # 测试数据
            test_entities = [
                {"name": "测试用户A", "type": "人物"},
                {"name": "测试公司B", "type": "组织"},
                {"name": "测试城市C", "type": "地点"},
            ]

            test_relations = [
                {"source": "测试用户A", "target": "测试公司B", "relation": "工作于"},
                {"source": "测试公司B", "target": "测试城市C", "relation": "位于"},
            ]

            # 保存
            print("\n保存测试数据...")
            store.save(test_entities, test_relations, "这是测试数据")
            print("✓ 数据保存成功")

            # 搜索实体
            print("\n搜索实体 '测试'...")
            results = store.search_entities("测试")
            print(f"✓ 找到 {len(results)} 个实体:")
            for e in results:
                print(f"  · {e['name']} [{e['type']}]")

            # 查询关系
            print("\n查询 '测试用户A' 的关系...")
            relations = store.get_relations("测试用户A")
            print(f"✓ 找到 {len(relations)} 条关系:")
            for r in relations:
                print(f"  · {r['from']} --[{r['relation']}]--> {r['to']}")

            # 统计
            stats = store.get_stats()
            print(f"\n✓ 当前图谱统计: {stats['entity_count']} 个实体, {stats['relation_count']} 条关系")

            return True

    except Exception as e:
        print(f"✗ Neo4j 操作失败: {e}")
        import traceback
        traceback.print_exc()
        return False


def test_chatbot_commands():
    """测试聊天机器人命令解析"""
    print("\n" + "=" * 60)
    print("测试 4: 聊天机器人命令")
    print("=" * 60)

    try:
        from neo4j_store import Neo4jStore

        with Neo4jStore() as store:
            # 先保存一些测试数据
            store.save(
                [{"name": "测试用户A", "type": "人物"}],
                [],
                "测试数据"
            )

            # 测试查询功能
            print("\n测试实体搜索:")
            results = store.search_entities("测试")
            print(f"  ✓ 找到 {len(results)} 个实体")

            print("\n测试关系查询:")
            relations = store.get_relations("测试用户A")
            print(f"  ✓ 找到 {len(relations)} 条关系")

            print("\n测试统计功能:")
            stats = store.get_stats()
            print(f"  ✓ 实体 {stats['entity_count']} 个，关系 {stats['relation_count']} 条")

            print("\n✓ 命令测试完成")
            return True

    except Exception as e:
        print(f"✗ 聊天机器人测试失败: {e}")
        import traceback
        traceback.print_exc()
        return False


def run_interactive_test():
    """运行交互式测试"""
    print("\n" + "=" * 60)
    print("交互式测试")
    print("=" * 60)
    print("\n启动聊天机器人进行手动测试...")
    print("提示: 输入 'exit' 退出\n")

    try:
        from chat_bot import run
        run()

    except KeyboardInterrupt:
        print("\n\n测试中断")
    except Exception as e:
        print(f"\n✗ 交互式测试失败: {e}")
        import traceback
        traceback.print_exc()


def main():
    """主测试流程"""
    print("\n" + "=" * 60)
    print("Neo4j 对话机器人 - 自动化测试")
    print("=" * 60)

    results = []

    # 1. 测试 Neo4j 连接
    results.append(("Neo4j 连接", test_neo4j_connection()))

    if not results[0][1]:
        print("\n❌ Neo4j 连接失败，无法继续测试")
        print("请确保:")
        print("  1. Neo4j 服务已启动")
        print("  2. config.py 中的连接配置正确")
        print("  3. 用户名和密码正确")
        sys.exit(1)

    # 2. 测试实体提取
    results.append(("实体关系提取", test_entity_extraction()))

    # 3. 测试 Neo4j 操作
    results.append(("Neo4j 读写", test_neo4j_operations()))

    # 4. 测试聊天机器人
    results.append(("聊天机器人命令", test_chatbot_commands()))

    # 汇总结果
    print("\n" + "=" * 60)
    print("测试结果汇总")
    print("=" * 60)

    for name, passed in results:
        status = "✓ 通过" if passed else "✗ 失败"
        print(f"  {status}  {name}")

    passed_count = sum(1 for _, p in results if p)
    total_count = len(results)

    print(f"\n总计: {passed_count}/{total_count} 测试通过")

    # 询问是否进行交互式测试
    if passed_count == total_count:
        print("\n" + "=" * 60)
        try:
            choice = input("\n所有自动化测试通过！是否进行交互式测试？(y/n): ").strip().lower()
            if choice in ['y', 'yes', '是']:
                run_interactive_test()
        except (EOFError, KeyboardInterrupt):
            print("\n跳过交互式测试")

    print("\n测试完成！")


if __name__ == "__main__":
    main()
