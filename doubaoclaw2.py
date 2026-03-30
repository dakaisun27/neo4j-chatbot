import os
from openai import OpenAI

# ========== 配置部分 ==========
API_KEY = "3f09b010-205f-4ad2-9ed8-f088574bbed8"  # <-- 请替换为您的真实API Key
BASE_URL = "https://ark.cn-beijing.volces.com/api/v3"
MODEL = "doubao-seed-2-0-code-preview-260215"
# =============================

def main():
    # 初始化Ark客户端
    client = OpenAI(
        base_url=BASE_URL,
        api_key=API_KEY,
    )

    # 初始化对话历史，设定AI的角色（可选）
    messages = [
        {
            "role": "system",
            "content": "你是一个乐于助人的AI助手，并且可以执行一些简单的系统命令，比如创建文件。请用简洁、友好的语言回答用户的问题。"
        }
    ]

    print("欢迎来到AI对话助手！")
    print("你可以和我聊天，也可以尝试输入命令，例如：'新建文件 test.txt'\n")
    print("输入 'exit' 或 'quit' 可退出对话。\n")

    # 对话主循环
    while True:
        # 获取用户输入
        user_input = input("你: ").strip()

        # 检查是否退出
        if user_input.lower() in ['exit', 'quit', '退出']:
            print("AI助手: 再见！")
            break

        if not user_input:
            print("AI助手: 请输入你的问题或指令。")
            continue

        # ========== 新增功能：检测并执行特定命令 ==========
        # 检测是否是“新建文件”命令
        if user_input.startswith("新建文件"):
            # 解析文件名
            parts = user_input.split()
            if len(parts) >= 2:
                filename = parts[1]
                try:
                    # 使用CMD命令创建文件 (Windows)
                    # 'echo.' 会创建一个空文件，如果文件已存在则清空内容
                    os.system(f'echo. > "{filename}"')
                    print(f"AI助手: 已成功在当前目录创建文件 '{filename}'。\n")
                except Exception as e:
                    print(f"AI助手: 创建文件失败。错误信息: {e}\n")
            else:
                print("AI助手: 请指定文件名。例如：新建文件 myfile.txt\n")
            # 执行完命令后，跳过后续的AI对话流程
            continue
        # ==================================================

        # 如果不是特定命令，则继续进行AI对话
        # 将用户输入添加到对话历史
        messages.append({"role": "user", "content": user_input})

        try:
            # 调用API获取回复
            response = client.chat.completions.create(
                model=MODEL,
                messages=messages
            )

            # 获取AI的回复内容
            ai_response = response.choices[0].message.content
            print(f"AI助手: {ai_response}\n")

            # 将AI的回复添加到对话历史，以便进行多轮对话
            messages.append({"role": "assistant", "content": ai_response})

        except Exception as e:
            print(f"AI助手: 抱歉，我现在有点忙，暂时无法回答你的问题。错误信息: {e}\n")
            # 可以选择在这里清除对话历史，或者继续尝试
            # messages = [messages[0]] # 只保留系统角色设定

if __name__ == "__main__":
    main()