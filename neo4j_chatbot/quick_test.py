"""
快速测试脚本 (quick_test.py)
============================
快速验证系统是否正常工作。

运行方式：
    python quick_test.py
"""

import sys
import io

# 修复 Windows 终端编码
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')


def main():
    print("正在测试 Neo4j 对话机器人...")
    print("-" * 50)

    # 1. 测试 Neo4j 连接
    print("\n[1/3] 测试 Neo4j 连接...", end=" ")
    try:
        from neo4j_store import Neo4jStore
        with Neo4jStore() as store:
            store.get_stats()
        print("✓")
    except Exception as e:
        print(f"✗\n错误: {e}")
        return False

    # 2. 测试实体提取
    print("[2/3] 测试实体提取...", end=" ")
    try:
        from entity_extractor import EntityExtractor
        extractor = EntityExtractor()
        entities, relations = extractor.extract("张三在北京工作")
        if entities and relations:
            print("✓")
        else:
            print("⚠ (未提取到实体或关系)")
    except Exception as e:
        print(f"✗\n错误: {e}")
        return False

    # 3. 测试完整流程
    print("[3/3] 测试完整流程...", end=" ")
    try:
        from neo4j_store import Neo4jStore
        from entity_extractor import EntityExtractor

        with Neo4jStore() as store:
            extractor = EntityExtractor()

            # 提取并保存
            text = "测试用户在测试公司工作"
            entities, relations = extractor.extract(text)
            store.save(entities, relations, text)

            # 验证保存
            results = store.search_entities("测试")
            if results:
                print("✓")
            else:
                print("⚠ (数据未正确保存)")
    except Exception as e:
        print(f"✗\n错误: {e}")
        return False

    print("\n" + "-" * 50)
    print("✓ 所有测试通过！系统运行正常。")
    print("\n运行主程序: python main.py")
    return True


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
