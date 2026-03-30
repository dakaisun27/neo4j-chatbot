# Neo4j 对话机器人 v2.0

## 项目结构

```
neo4j_chatbot_v2/
├── config/                 # 配置模块
│   ├── __init__.py
│   ├── settings.py        # 配置管理
│   └── .env.example       # 环境变量示例
│
├── core/                   # 核心功能模块
│   ├── __init__.py
│   ├── database/          # 数据库操作
│   │   ├── __init__.py
│   │   └── neo4j_store.py
│   ├── ai/                # AI 相关
│   │   ├── __init__.py
│   │   ├── chat_client.py
│   │   └── entity_extractor.py
│   └── file_ops/          # 文件操作
│       ├── __init__.py
│       └── file_manager.py
│
├── cli/                    # 命令行界面模块
│   ├── __init__.py
│   ├── chat_bot.py        # 终端对话机器人
│   └── commands.py        # 命令处理
│
├── web/                    # Web 界面模块
│   ├── __init__.py
│   ├── app.py             # Flask 应用
│   ├── routes/            # 路由
│   │   ├── __init__.py
│   │   ├── chat.py
│   │   ├── graph.py
│   │   └── file.py
│   ├── templates/         # HTML 模板
│   │   └── index.html
│   └── static/            # 静态资源
│       ├── css/
│       ├── js/
│       └── img/
│
├── utils/                  # 工具模块
│   ├── __init__.py
│   ├── logger.py          # 日志工具
│   └── helpers.py         # 辅助函数
│
├── tests/                  # 测试模块
│   ├── __init__.py
│   ├── test_core.py
│   ├── test_cli.py
│   └── test_web.py
│
├── docs/                   # 文档
│   ├── README.md
│   ├── QUICKSTART.md
│   └── API.md
│
├── requirements.txt        # 依赖
├── setup.py               # 安装脚本
├── run_cli.py             # 启动终端版本
├── run_web.py             # 启动 Web 版本
└── README.md              # 主文档
```

## 模块说明

### config/ - 配置模块
集中管理所有配置，支持环境变量覆盖。

### core/ - 核心功能模块
- **database/**: Neo4j 数据库操作
- **ai/**: AI 对话和实体提取
- **file_ops/**: 文件操作功能

### cli/ - 命令行界面模块
终端版本的对话机器人和命令处理。

### web/ - Web 界面模块
Flask Web 应用，包含路由、模板和静态资源。

### utils/ - 工具模块
日志、辅助函数等通用工具。

### tests/ - 测试模块
单元测试和集成测试。

### docs/ - 文档
项目文档和使用指南。

## 快速开始

```bash
# 安装
pip install -e .

# 启动终端版本
python run_cli.py

# 启动 Web 版本
python run_web.py
```

## 特点

- 📦 模块化设计
- 🔧 易于扩展
- 📝 完整文档
- ✅ 单元测试
- 🎨 清晰结构
