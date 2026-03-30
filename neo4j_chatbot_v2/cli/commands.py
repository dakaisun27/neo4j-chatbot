"""
命令处理器
==========
处理用户输入的各种命令。
"""

from core import Neo4jStore, EntityExtractor, FileManager


class CommandHandler:
    """命令处理器"""

    def __init__(self, store: Neo4jStore, extractor: EntityExtractor):
        self.store = store
        self.extractor = extractor
        self.file_manager = FileManager()

    def handle_record(self, content: str) -> str:
        """处理 /记录 命令"""
        if not content:
            return "请提供要记录的内容，例如：/记录 张三在北京工作"

        entities, relations = self.extractor.extract(content)

        if entities or relations:
            self.store.save(entities, relations, content)
            result = f"✅ 已记录！提取到 {len(entities)} 个实体，{len(relations)} 条关系\n"
            if entities:
                result += "  实体: " + ", ".join([f"{e['name']}[{e['type']}]" for e in entities]) + "\n"
            if relations:
                result += "  关系: " + ", ".join([f"{r['source']}->{r['target']}" for r in relations])
            return result
        else:
            return "未能从内容中提取到实体或关系。"

    def handle_extract(self, limit: int = 50) -> str:
        """处理 /提取记录 命令"""
        entities = self.store.get_all_entities(limit=limit)
        relations = self.store.get_all_relations(limit=limit)

        if not entities and not relations:
            return "图谱中暂无数据。"

        result = f"从图谱中提取到 {len(entities)} 个实体，{len(relations)} 条关系\n\n"

        # 显示实体
        if entities:
            result += "【实体列表】\n"
            entity_by_type = {}
            for e in entities:
                etype = e['type']
                if etype not in entity_by_type:
                    entity_by_type[etype] = []
                entity_by_type[etype].append(e['name'])

            for etype, names in sorted(entity_by_type.items()):
                result += f"  {etype}: {', '.join(names)}\n"
            result += "\n"

        # 显示关系
        if relations:
            result += "【关系列表】\n"
            for i, r in enumerate(relations, 1):
                result += f"  {i}. {r['from']} --[{r['relation']}]--> {r['to']}\n"
                if r.get('source_text'):
                    source = r['source_text'][:50]
                    if len(r['source_text']) > 50:
                        source += "..."
                    result += f"     来源: {source}\n"

        return result

    def handle_create_file(self, filename: str) -> str:
        """处理 写个文件 命令"""
        if not filename:
            return "请指定文件名。例如：写个文件 test.txt"

        success, path, error = self.file_manager.create_file(filename)

        if success:
            return f"✅ 已成功创建文件 '{filename}'\n  路径: {path}"
        else:
            return f"❌ 创建文件失败: {error}"
