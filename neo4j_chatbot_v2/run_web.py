"""
启动 Web 版本
=============
"""

import sys
from pathlib import Path

# 添加项目根目录到 Python 路径
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from web.app import app

if __name__ == "__main__":
    print("\n" + "=" * 60)
    print("Neo4j 对话机器人 Web 服务")
    print("=" * 60)
    print("\n访问地址: http://localhost:5000")
    print("按 Ctrl+C 停止服务\n")

    app.run(host='0.0.0.0', port=5000, debug=True)
