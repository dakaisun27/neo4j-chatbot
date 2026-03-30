"""
对话机器人模块 (chat_bot.py)
=============================
终端多轮对话 + Neo4j 知识图谱手动存储 + 文件操作。

使用 /记录 命令将内容提取为实体关系并存入 Neo4j。
使用 /提取记录 命令从图谱中提取并显示已存储的知识。
使用 写个文件 命令在当前目录创建文件。
普通对话不会自动存储，只用于与 AI 交流。

命令列表
--------
- ``/记录 <内容>``       将指定内容提取实体关系并存入知识图谱
- ``/提取记录 [数量]``   从图谱中提取并显示实体关系（默认50条）
- ``写个文件 <文件名>``  在当前目录创建空文件
- ``exit`` / ``quit`` / ``退出``  结束程序
"""

import sys
import io
import os

from openai import OpenAI

from config import API_KEY, BASE_URL, CHAT_MODEL
from entity_extractor import EntityExtractor
from neo4j_store import Neo4jStore

# 修复 Windows 终端 GBK 编码
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

_SYSTEM_PROMPT = "你是一个乐于助人的AI助手，请用简洁、友好的语言回答用户的问题。"


def run():
    """启动终端对话循环，直到用户输入退出命令。"""

    # 初始化各模块
    client = OpenAI(base_url=BASE_URL, api_key=API_KEY)
    extractor = EntityExtractor()

    messages = [{"role": "system", "content": _SYSTEM_PROMPT}]

    print("欢迎来到AI对话助手！")
    print("特殊命令：")
    print("  /记录 <内容>       - 将内容存入知识图谱")
    print("  /提取记录 [数量]   - 从图谱中提取并显示实体关系")
    print("  写个文件 <文件名>  - 在当前目录创建文件")
    print("  exit / quit        - 退出程序")
    print()

    with Neo4jStore() as store:
        while True:
            user_input = input("你: ").strip()

            if user_input.lower() in ['exit', 'quit', '退出']:
                print("AI助手: 再见！")
                break

            if not user_input:
                print("AI助手: 请输入你的问题或指令。")
                continue

            # ---------- 内置命令 ----------
            # /记录 命令：将内容存入知识图谱
            if user_input.startswith("/记录"):
                content = user_input.removeprefix("/记录").strip()
                if not content:
                    print("AI助手: 请提供要记录的内容，例如：/记录 张三在北京工作\n")
                    continue

                # 提取实体关系并存入 Neo4j
                entities, relations = extractor.extract(content)
                if entities or relations:
                    store.save(entities, relations, content)
                    print(f"AI助手: 已记录！提取到 {len(entities)} 个实体，{len(relations)} 条关系")
                    if entities:
                        print("  实体:", ", ".join([f"{e['name']}[{e['type']}]" for e in entities]))
                    if relations:
                        print("  关系:", ", ".join([f"{r['source']}->{r['target']}" for r in relations]))
                else:
                    print("AI助手: 未能从内容中提取到实体或关系。")
                print()
                continue

            # /提取记录 命令：从图谱中提取并显示实体关系
            if user_input.startswith("/提取记录"):
                # 解析可选的数量参数
                parts = user_input.split()
                limit = 50  # 默认显示50条
                if len(parts) > 1 and parts[1].isdigit():
                    limit = int(parts[1])

                # 获取所有实体
                entities = store.get_all_entities(limit=limit)
                # 获取所有关系
                relations = store.get_all_relations(limit=limit)

                if not entities and not relations:
                    print("AI助手: 图谱中暂无数据。\n")
                    continue

                print(f"AI助手: 从图谱中提取到 {len(entities)} 个实体，{len(relations)} 条关系\n")

                # 显示实体
                if entities:
                    print("【实体列表】")
                    # 按类型分组显示
                    entity_by_type = {}
                    for e in entities:
                        etype = e['type']
                        if etype not in entity_by_type:
                            entity_by_type[etype] = []
                        entity_by_type[etype].append(e['name'])

                    for etype, names in sorted(entity_by_type.items()):
                        print(f"  {etype}: {', '.join(names)}")
                    print()

                # 显示关系
                if relations:
                    print("【关系列表】")
                    for i, r in enumerate(relations, 1):
                        print(f"  {i}. {r['from']} --[{r['relation']}]--> {r['to']}")
                        if r.get('source_text'):
                            # 显示来源文本的前50个字符
                            source = r['source_text'][:50]
                            if len(r['source_text']) > 50:
                                source += "..."
                            print(f"     来源: {source}")
                    print()

                continue

            # 写个文件 命令：在当前目录创建文件
            if user_input.startswith("写个文件"):
                parts = user_input.split()
                if len(parts) >= 2:
                    filename = parts[1]
                    try:
                        # 创建空文件
                        with open(filename, 'w', encoding='utf-8') as f:
                            f.write('')
                        # 获取绝对路径
                        abs_path = os.path.abspath(filename)
                        print(f"AI助手: ✅ 已成功创建文件 '{filename}'")
                        print(f"  路径: {abs_path}\n")
                    except Exception as e:
                        print(f"AI助手: ❌ 创建文件失败: {e}\n")
                else:
                    print("AI助手: 请指定文件名。例如：写个文件 test.txt\n")
                continue

            # ---------- 正常 AI 对话（不存储到知识图谱）----------
            messages.append({"role": "user", "content": user_input})

            try:
                response = client.chat.completions.create(
                    model=CHAT_MODEL,
                    messages=messages
                )
                ai_reply = response.choices[0].message.content
                print(f"AI助手: {ai_reply}\n")
                messages.append({"role": "assistant", "content": ai_reply})

            except Exception as e:
                print(f"AI助手: 抱歉，出现错误: {e}\n")
                if messages[-1]["role"] == "user":
                    messages.pop()


# 支持直接运行此文件
if __name__ == "__main__":
    run()
