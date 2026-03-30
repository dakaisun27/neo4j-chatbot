"""
主入口 (main.py)
================
程序启动入口，负责初始化并启动对话循环。

运行方式
--------
.. code-block:: bash

    python main.py

或在项目根目录下：

.. code-block:: bash

    python -m neo4j_chatbot.main

环境变量配置（可选）
--------------------
可通过环境变量覆盖 config.py 中的默认配置：

.. code-block:: bash

    export NEO4J_PASSWORD=your_password
    export DOUBAO_API_KEY=your_api_key
    python main.py

错误处理
--------
- Neo4j 连接失败时，程序会打印错误信息并退出
- 对话过程中的错误会被捕获，不会导致程序崩溃
"""

import sys

from neo4j.exceptions import ServiceUnavailable, AuthError

from neo4j_store import Neo4jStore
from chat_bot import run


def main() -> None:
    """
    主函数：测试 Neo4j 连接并启动对话循环。

    Returns
    -------
    None

    Raises
    ------
    SystemExit
        当 Neo4j 连接失败时退出程序。
    """
    try:
        # 测试 Neo4j 连接
        with Neo4jStore() as store:
            _ = store.get_stats()

        # 启动对话循环
        run()

    except AuthError:
        print("❌ Neo4j 认证失败，请检查用户名和密码配置。")
        print("   配置位置: neo4j_chatbot/config.py")
        print("   或设置环境变量: NEO4J_USER, NEO4J_PASSWORD")
        sys.exit(1)

    except ServiceUnavailable:
        print("❌ 无法连接到 Neo4j 数据库，请确认：")
        print("   1. Neo4j 服务已启动")
        print("   2. 连接地址正确（默认 bolt://localhost:7687）")
        print("   3. 防火墙未阻止 7687 端口")
        print("\n   配置位置: neo4j_chatbot/config.py")
        print("   或设置环境变量: NEO4J_URI")
        sys.exit(1)

    except KeyboardInterrupt:
        print("\n\n程序已中断。")
        sys.exit(0)

    except Exception as e:
        print(f"❌ 程序启动失败: {type(e).__name__}: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
