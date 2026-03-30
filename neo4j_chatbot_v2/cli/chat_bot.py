"""
终端对话机器人
==============
命令行界面的对话机器人。
"""

import sys
import io

from core import Neo4jStore, ChatClient, EntityExtractor
from .commands import CommandHandler

# 修复 Windows 终端编码
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')


class ChatBot:
    """终端对话机器人"""

    def __init__(self):
        self.client = ChatClient()
        self.store = Neo4jStore()
        self.extractor = EntityExtractor()
        self.command_handler = CommandHandler(self.store, self.extractor)
        self.messages = [
            {"role": "system", "content": "你是一个乐于助人的AI助手，请用简洁、友好的语言回答用户的问题。"}
        ]

    def print_welcome(self):
        """打印欢迎信息"""
        print("欢迎来到AI对话助手！")
        print("特殊命令：")
        print("  /记录 <内容>       - 将内容存入知识图谱")
        print("  /提取记录 [数量]   - 从图谱中提取并显示实体关系")
        print("  写个文件 <文件名>  - 在当前目录创建文件")
        print("  exit / quit        - 退出程序")
        print()

    def run(self):
        """启动对话循环"""
        self.print_welcome()

        try:
            while True:
                try:
                    user_input = input("你: ").strip()
                except (EOFError, KeyboardInterrupt):
                    print("\nAI助手: 再见！")
                    break

                if not user_input:
                    print("AI助手: 请输入你的问题或指令。")
                    continue

                if user_input.lower() in ['exit', 'quit', '退出']:
                    print("AI助手: 再见！")
                    break

                # 处理命令
                if user_input.startswith("/记录"):
                    content = user_input.removeprefix("/记录").strip()
                    result = self.command_handler.handle_record(content)
                    print(f"AI助手: {result}\n")
                    continue

                if user_input.startswith("/提取记录"):
                    parts = user_input.split()
                    limit = 50
                    if len(parts) > 1 and parts[1].isdigit():
                        limit = int(parts[1])
                    result = self.command_handler.handle_extract(limit)
                    print(f"AI助手: {result}\n")
                    continue

                if user_input.startswith("写个文件"):
                    parts = user_input.split()
                    filename = parts[1] if len(parts) >= 2 else ""
                    result = self.command_handler.handle_create_file(filename)
                    print(f"AI助手: {result}\n")
                    continue

                # 正常对话
                self.messages.append({"role": "user", "content": user_input})

                try:
                    ai_reply = self.client.chat(self.messages)
                    print(f"AI助手: {ai_reply}\n")
                    self.messages.append({"role": "assistant", "content": ai_reply})
                except Exception as e:
                    print(f"AI助手: 抱歉，出现错误: {e}\n")
                    if self.messages[-1]["role"] == "user":
                        self.messages.pop()

        finally:
            self.store.close()


def main():
    """主函数"""
    bot = ChatBot()
    bot.run()


if __name__ == "__main__":
    main()
