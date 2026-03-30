# Neo4j 对话机器人 v2.0 - 模块化重构版

## 项目结构

```
neo4j_chatbot_v2/
├── config/                    # 配置模块
│   ├── __init__.py
│   ├── settings.py           # 配置管理（LLM + Neo4j）
│   └── .env.example          # 环境变量示例
│
├── core/                      # 核心功能模块
│   ├── __init__.py
│   ├── database/             # 数据库操作
│   │   ├── __init__.py
│   │   └── neo4j_store.py   # Neo4j 存储封装
│   ├── ai/                   # AI 相关
│   │   ├── __init__.py
│   │   ├── chat_client.py   # AI 对话客户端
│   │   └── entity_extractor.py  # 实体关系提取
│   └── file_ops/             # 文件操作
│       ├── __init__.py
│       └── file_manager.py  # 文件管理器
│
├── cli/                       # 命令行界面模块
│   ├── __init__.py
│   ├── chat_bot.py           # 终端对话机器人
│   └── commands.py           # 命令处理器
│
├── web/                       # Web 界面模块
│   ├── __init__.py
│   ├── app.py                # Flask 应用
│   └── templates/            # HTML 模板
│       └── index.html
│
├── utils/                     # 工具模块
│   └── __init__.py
│
├── tests/                     # 测试模块
│   └── __init__.py
│
├── docs/                      # 文档
│   └── README.md
│
├── requirements.txt           # 依赖
├── run_cli.py                # 启动终端版本
├── run_web.py                # 启动 Web 版本
└── README.md                 # 主文档
```

## 模块说明

### 1. config/ - 配置模块
**职责**：集中管理所有配置项
- `settings.py`: LLM API 配置、Neo4j 连接配置
- `.env.example`: 环境变量模板

**优点**：
- 配置集中管理
- 支持环境变量覆盖
- 易于维护

### 2. core/ - 核心功能模块
**职责**：提供核心业务功能

#### core/database/
- `neo4j_store.py`: Neo4j 数据库操作封装
  - 实体和关系的 CRUD
  - 查询和统计功能

#### core/ai/
- `chat_client.py`: AI 对话客户端
  - 封装 OpenAI 兼容 API
  - 统一对话接口
- `entity_extractor.py`: 实体关系提取
  - 使用 LLM 提取实体
  - 识别实体关系

#### core/file_ops/
- `file_manager.py`: 文件操作管理
  - 文件创建
  - 路径处理

**优点**：
- 功能模块化
- 职责清晰
- 易于测试
- 可独立使用

### 3. cli/ - 命令行界面模块
**职责**：提供终端交互界面

- `chat_bot.py`: 终端对话机器人主程序
- `commands.py`: 命令处理器
  - `/记录` 命令
  - `/提取记录` 命令
  - `写个文件` 命令

**优点**：
- 界面与逻辑分离
- 命令处理统一
- 易于扩展新命令

### 4. web/ - Web 界面模块
**职责**：提供 Web 图形界面

- `app.py`: Flask Web 应用
- `templates/`: HTML 模板
- `routes/`: API 路由（可扩展）

**优点**：
- Web 功能独立
- 可单独部署
- 易于扩展 API

### 5. utils/ - 工具模块
**职责**：提供通用工具函数

**可扩展**：
- 日志工具
- 辅助函数
- 装饰器等

### 6. tests/ - 测试模块
**职责**：单元测试和集成测试

**可扩展**：
- 核心模块测试
- CLI 测试
- Web API 测试

## 使用方式

### 安装依赖

```bash
cd neo4j_chatbot_v2
pip install -r requirements.txt
```

### 配置

编辑 `config/settings.py` 或设置环境变量：

```bash
export NEO4J_PASSWORD=12345678
export DOUBAO_API_KEY=your_api_key
```

### 启动终端版本

```bash
python run_cli.py
```

### 启动 Web 版本

```bash
python run_web.py
# 访问 http://localhost:5000
```

## 模块化优势

### 1. 清晰的职责划分
- 每个模块有明确的职责
- 避免代码耦合
- 易于理解和维护

### 2. 易于扩展
- 添加新功能只需在对应模块中扩展
- 不影响其他模块
- 支持插件化

### 3. 便于测试
- 每个模块可独立测试
- 模拟依赖更容易
- 提高测试覆盖率

### 4. 代码复用
- 核心模块可被 CLI 和 Web 共同使用
- 避免重复代码
- 统一业务逻辑

### 5. 团队协作
- 不同成员可负责不同模块
- 减少代码冲突
- 提高开发效率

## 与旧版本对比

### 旧版本（扁平结构）
```
neo4j_chatbot/
├── config.py
├── neo4j_store.py
├── entity_extractor.py
├── chat_bot.py
├── web_app.py
└── ...
```

**问题**：
- 所有文件在同一目录
- 职责不清晰
- 难以扩展
- 代码耦合

### 新版本（模块化结构）
```
neo4j_chatbot_v2/
├── config/
├── core/
│   ├── database/
│   ├── ai/
│   └── file_ops/
├── cli/
├── web/
└── ...
```

**优势**：
- 模块化清晰
- 职责明确
- 易于扩展
- 代码解耦

## 扩展示例

### 添加新命令

1. 在 `cli/commands.py` 添加处理方法：
```python
def handle_new_command(self, args):
    # 处理逻辑
    return result
```

2. 在 `cli/chat_bot.py` 添加命令识别：
```python
if user_input.startswith("/新命令"):
    result = self.command_handler.handle_new_command(args)
```

### 添加新的数据库操作

在 `core/database/neo4j_store.py` 添加新方法：
```python
def new_query(self, params):
    with self._driver.session() as session:
        # 查询逻辑
        return result
```

### 添加新的 Web API

1. 创建 `web/routes/new_route.py`
2. 在 `web/app.py` 注册路由

## 测试

```bash
# 测试 CLI
python run_cli.py

# 测试 Web
python run_web.py

# 运行单元测试（待实现）
pytest tests/
```

## 部署

### 开发环境
```bash
python run_web.py
```

### 生产环境
```bash
gunicorn -w 4 -b 0.0.0.0:5000 web.app:app
```

## 总结

新的模块化结构具有以下优势：

✅ **清晰的架构**：每个模块职责明确
✅ **易于维护**：修改某个功能不影响其他部分
✅ **便于扩展**：添加新功能更简单
✅ **代码复用**：核心模块可被多个界面使用
✅ **团队协作**：不同成员可并行开发不同模块
✅ **易于测试**：每个模块可独立测试

这是一个更加专业和可维护的项目结构！
