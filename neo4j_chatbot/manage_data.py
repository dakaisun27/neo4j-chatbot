"""
数据管理工具 (manage_data.py)
==============================
用于管理 Neo4j 图谱数据的实用工具。

功能：
- 查看数据统计
- 导出数据
- 清空数据库
- 查看存储位置
"""

import sys
import io
import json
from datetime import datetime

if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

from neo4j_store import Neo4jStore
from config import NEO4J_URI, NEO4J_USER


def show_stats():
    """显示数据统计"""
    print("\n" + "=" * 60)
    print("数据统计")
    print("=" * 60)

    with Neo4jStore() as store:
        stats = store.get_stats()
        entities = store.get_all_entities(limit=1000)
        relations = store.get_all_relations(limit=1000)

        print(f"\n总计：")
        print(f"  实体数量: {stats['entity_count']}")
        print(f"  关系数量: {stats['relation_count']}")

        # 按类型统计实体
        if entities:
            print(f"\n实体类型分布：")
            type_count = {}
            for e in entities:
                etype = e['type']
                type_count[etype] = type_count.get(etype, 0) + 1

            for etype, count in sorted(type_count.items(), key=lambda x: -x[1]):
                print(f"  {etype}: {count}")

        print(f"\n连接信息：")
        print(f"  数据库地址: {NEO4J_URI}")
        print(f"  用户名: {NEO4J_USER}")


def export_data(output_file=None):
    """导出数据"""
    if not output_file:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_file = f"neo4j_export_{timestamp}.json"

    print("\n" + "=" * 60)
    print("导出数据")
    print("=" * 60)

    with Neo4jStore() as store:
        entities = store.get_all_entities(limit=10000)
        relations = store.get_all_relations(limit=10000)

        data = {
            "export_time": datetime.now().isoformat(),
            "entity_count": len(entities),
            "relation_count": len(relations),
            "entities": entities,
            "relations": relations,
        }

        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

        print(f"\n✓ 数据已导出到: {output_file}")
        print(f"  实体: {len(entities)} 个")
        print(f"  关系: {len(relations)} 条")


def export_text(output_file=None):
    """导出为文本格式"""
    if not output_file:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_file = f"neo4j_export_{timestamp}.txt"

    print("\n" + "=" * 60)
    print("导出文本")
    print("=" * 60)

    with Neo4jStore() as store:
        entities = store.get_all_entities(limit=10000)
        relations = store.get_all_relations(limit=10000)

        with open(output_file, 'w', encoding='utf-8') as f:
            f.write("=" * 60 + "\n")
            f.write(f"Neo4j 图谱数据导出\n")
            f.write(f"导出时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write("=" * 60 + "\n\n")

            # 实体
            f.write(f"【实体列表】({len(entities)} 个)\n")
            f.write("-" * 60 + "\n")
            entity_by_type = {}
            for e in entities:
                etype = e['type']
                if etype not in entity_by_type:
                    entity_by_type[etype] = []
                entity_by_type[etype].append(e['name'])

            for etype, names in sorted(entity_by_type.items()):
                f.write(f"\n{etype}:\n")
                for name in names:
                    f.write(f"  - {name}\n")

            # 关系
            f.write(f"\n\n【关系列表】({len(relations)} 条)\n")
            f.write("-" * 60 + "\n")
            for i, r in enumerate(relations, 1):
                f.write(f"\n{i}. {r['from']} --[{r['relation']}]--> {r['to']}\n")
                if r.get('source_text'):
                    source = r['source_text'][:100]
                    if len(r['source_text']) > 100:
                        source += "..."
                    f.write(f"   来源: {source}\n")

        print(f"\n✓ 数据已导出到: {output_file}")
        print(f"  实体: {len(entities)} 个")
        print(f"  关系: {len(relations)} 条")


def clear_database():
    """清空数据库"""
    print("\n" + "=" * 60)
    print("清空数据库")
    print("=" * 60)

    print("\n⚠️  警告：此操作将删除所有数据，无法恢复！")
    confirm = input("确认清空数据库？(输入 yes 确认): ").strip().lower()

    if confirm != 'yes':
        print("操作已取消。")
        return

    with Neo4jStore() as store:
        with store._driver.session() as session:
            result = session.run("MATCH (n) RETURN count(n) AS cnt").single()
            count = result["cnt"]

            if count == 0:
                print("\n数据库已经是空的。")
                return

            print(f"\n正在删除 {count} 个节点...")
            session.run("MATCH (n) DETACH DELETE n")
            print("✓ 数据库已清空。")


def show_storage_info():
    """显示存储位置信息"""
    print("\n" + "=" * 60)
    print("存储位置信息")
    print("=" * 60)

    print(f"\n数据库连接：")
    print(f"  URI: {NEO4J_URI}")
    print(f"  用户: {NEO4J_USER}")

    print(f"\n数据存储位置取决于 Neo4j 安装方式：")
    print(f"\n1. Docker 安装：")
    print(f"   容器内: /data")
    print(f"   查看命令: docker inspect neo4j | grep -A 10 Mounts")

    print(f"\n2. Neo4j Desktop：")
    print(f"   Windows: C:\\Users\\<用户名>\\.Neo4jDesktop\\relate-data\\dbmss\\<ID>\\data")
    print(f"   macOS: ~/Library/Application Support/Neo4j Desktop/...")
    print(f"   Linux: ~/.config/Neo4j Desktop/...")

    print(f"\n3. 服务器安装：")
    print(f"   Windows: C:\\Program Files\\Neo4j\\<版本>\\data")
    print(f"   Linux: /var/lib/neo4j/data")
    print(f"   macOS: /usr/local/var/neo4j/data")

    print(f"\n详细信息请查看: STORAGE.md")


def main():
    """主菜单"""
    while True:
        print("\n" + "=" * 60)
        print("Neo4j 数据管理工具")
        print("=" * 60)
        print("\n请选择操作：")
        print("  1. 查看数据统计")
        print("  2. 导出数据 (JSON)")
        print("  3. 导出数据 (文本)")
        print("  4. 清空数据库")
        print("  5. 查看存储位置")
        print("  0. 退出")

        choice = input("\n请输入选项 (0-5): ").strip()

        if choice == '1':
            show_stats()
        elif choice == '2':
            export_data()
        elif choice == '3':
            export_text()
        elif choice == '4':
            clear_database()
        elif choice == '5':
            show_storage_info()
        elif choice == '0':
            print("\n再见！")
            break
        else:
            print("\n无效选项，请重新选择。")

        input("\n按回车键继续...")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n程序已中断。")
    except Exception as e:
        print(f"\n错误: {e}")
        import traceback
        traceback.print_exc()
