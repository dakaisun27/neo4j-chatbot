# Neo4j 对话机器人 🤖

一个集成 Neo4j 知识图谱的 AI 对话助手，能够自动从对话中提取实体和关系，并构建可查询的知识网络。

## ✨ 功能特点

- 💬 **自然对话**：与 AI 进行流畅的多轮对话
- 📝 **手动记录**：使用 `/记录` 命令将内容存入知识图谱
- 🔍 **提取查看**：使用 `/提取记录` 命令查看图谱中的所有知识
- 🧠 **智能提取**：自动识别内容中的实体（人物、地点、组织、事件等）
- 🔗 **关系建模**：自动发现实体之间的关系
- 📊 **图谱存储**：将知识持久化到 Neo4j 图数据库
- 🏗️ **模块化设计**：清晰的代码结构，易于扩展和维护

## 📁 项目结构

```
neo4j_chatbot/
├── __init__.py           # 包初始化
├── config.py             # 配置管理（API、数据库连接）
├── neo4j_store.py        # Neo4j 数据库操作封装
├── entity_extractor.py   # 实体关系提取逻辑
├── chat_bot.py           # 对话机器人主逻辑
└── main.py               # 程序入口

requirements.txt          # Python 依赖
.env.example              # 环境变量示例
README.md                 # 本文档
```

## 🚀 快速开始

### 1. 环境准备

**Python 版本要求**：Python 3.8+

**安装依赖**：

```bash
pip install -r requirements.txt
```

### 2. 安装 Neo4j

#### 方式一：使用 Docker（推荐）

```bash
docker run -d \
  --name neo4j \
  -p 7474:7474 -p 7687:7687 \
  -e NEO4J_AUTH=neo4j/your_password \
  neo4j:latest
```

访问 http://localhost:7474 验证安装成功。

#### 方式二：Neo4j Desktop

1. 下载 [Neo4j Desktop](https://neo4j.com/download/)
2. 创建新数据库并启动
3. 记录用户名和密码（默认用户名为 `neo4j`）

### 3. 配置

#### 方式一：修改配置文件（开发环境）

编辑 `neo4j_chatbot/config.py`：

```python
# Neo4j 配置
NEO4J_URI = "bolt://localhost:7687"
NEO4J_USER = "neo4j"
NEO4J_PASSWORD = "your_password"  # 修改为你的密码

# API 配置
API_KEY = "your_api_key"  # 修改为你的豆包 API Key
```

#### 方式二：使用环境变量（生产环境推荐）

复制示例配置文件：

```bash
cp .env.example .env
```

编辑 `.env` 文件：

```bash
NEO4J_PASSWORD=your_password
DOUBAO_API_KEY=your_api_key
```

加载环境变量：

```bash
# Linux/macOS
export $(cat .env | xargs)

# Windows PowerShell
Get-Content .env | ForEach-Object { $var = $_.Split('='); [Environment]::SetEnvironmentVariable($var[0], $var[1]) }
```

### 4. 运行

**方式一：Web 界面（推荐）**

```bash
cd neo4j_chatbot
python web_app.py
```

然后访问 http://localhost:5000

**方式二：终端命令行**

```bash
cd neo4j_chatbot
python -X utf8 chat_bot.py
```

或从项目根目录：

```bash
python -m neo4j_chatbot.main
```

## 📖 使用指南

### Web 界面

启动 Web 服务后，在浏览器中访问 http://localhost:5000

**功能特点**：
- 🎨 现代化的聊天界面
- 📊 实时统计显示
- 🔍 图谱内容查看
- 💬 流畅的对话体验

**使用方法**：
1. 在输入框输入消息与 AI 对话
2. 使用 `/记录 <内容>` 存入知识图谱
3. 使用 `写个文件 <文件名>` 创建文件
4. 点击 "查看图谱" 查看所有实体和关系

详细说明：[WEB_GUIDE.md](WEB_GUIDE.md)

### 终端命令行

#### 基本对话

普通对话不会存储到知识图谱，只用于与 AI 交流：

```
你: 你好
AI助手: 你好呀😊！请问有什么我能帮你的？

你: 今天天气怎么样
AI助手: 我无法获取实时天气信息...
```

### 记录到知识图谱

使用 `/记录` 命令将内容存入知识图谱：

```
你: /记录 张三是一名软件工程师，他在北京的字节跳动工作
AI助手: 已记录！提取到 3 个实体，2 条关系
  实体: 张三[人物], 软件工程师[概念], 字节跳动[组织]
  关系: 张三->软件工程师, 张三->字节跳动

你: /记录 李四是张三的同事，他负责前端开发
AI助手: 已记录！提取到 2 个实体，2 条关系
  实体: 李四[人物], 张三[人物]
  关系: 李四->张三, 李四->前端开发
```

### 内置命令

#### 1. 记录到知识图谱

```
你: /记录 王五毕业于清华大学计算机系
AI助手: 已记录！提取到 2 个实体，1 条关系
  实体: 王五[人物], 清华大学计算机系[组织]
  关系: 王五->清华大学计算机系
```

#### 2. 提取图谱记录

从图谱中提取并显示已存储的实体和关系：

```
你: /提取记录
AI助手: 从图谱中提取到 23 个实体，18 条关系

【实体列表】
  人物: 张三, 李四, 王五
  地点: 北京, 上海
  组织: 字节跳动, 腾讯, 清华大学

【关系列表】
  1. 张三 --[工作于]--> 字节跳动
     来源: 张三是一名软件工程师，在北京的字节跳动工作
  2. 李四 --[是同事]--> 张三
     来源: 李四是张三的同事，负责前端开发
  ...
```

可以指定显示数量：

```
你: /提取记录 10
AI助手: 从图谱中提取到 10 个实体，10 条关系
```

#### 3. 创建文件

在当前目录创建文件：

```
你: 写个文件 test.txt
AI助手: ✅ 已成功创建文件 'test.txt'
  路径: D:\claudecode\dtclaw\neo4j_chatbot\test.txt

你: 写个文件 hello.py
AI助手: ✅ 已成功创建文件 'hello.py'
  路径: D:\claudecode\dtclaw\neo4j_chatbot\hello.py
```

#### 4. 退出程序

```
你: 查询实体 张三
AI助手: 找到 1 个实体：
  · 张三  [人物]
#### 3. 退出程序

```
你: exit
AI助手: 再见！
```

或使用 `quit`、`退出`、`Ctrl+C`。

## 🗄️ 数据管理

### 查看数据统计

使用数据管理工具：

```bash
python -X utf8 manage_data.py
```

功能菜单：
1. 查看数据统计 - 显示实体和关系数量、类型分布
2. 导出数据 (JSON) - 导出为 JSON 格式
3. 导出数据 (文本) - 导出为可读文本
4. 清空数据库 - 删除所有数据
5. 查看存储位置 - 显示数据存储路径

### 数据存储位置

图谱数据存储在 Neo4j 数据库中，具体位置取决于安装方式：

**Docker 安装**：
- 容器内：`/data`
- 持久化：使用 `-v` 挂载到宿主机

**Neo4j Desktop**：
- Windows: `C:\Users\<用户名>\.Neo4jDesktop\relate-data\dbmss\<ID>\data`
- macOS: `~/Library/Application Support/Neo4j Desktop/...`

**服务器安装**：
- Windows: `C:\Program Files\Neo4j\<版本>\data`
- Linux: `/var/lib/neo4j/data`

详细信息请查看 [STORAGE.md](STORAGE.md)

### 数据备份

**方法 1：使用管理工具**
```bash
python -X utf8 manage_data.py
# 选择 2 或 3 导出数据
```

**方法 2：在程序中导出**
```bash
python -X utf8 chat_bot.py
/提取记录 10000 > backup.txt
```

**方法 3：Neo4j 数据库备份**
```bash
docker exec neo4j neo4j-admin dump --database=neo4j --to=/backups/neo4j.dump
```

## 🔧 高级配置

### 自定义提取提示词

编辑 `config.py` 中的 `EXTRACT_PROMPT_TEMPLATE`，可以调整实体类型、关系描述风格等。

### 使用不同的 LLM 模型

```python
# config.py
CHAT_MODEL = "your-chat-model"        # 对话模型
EXTRACT_MODEL = "your-extract-model"  # 提取模型（可使用更轻量的模型）
```

### 调整提取温度

```python
# config.py
EXTRACT_TEMPERATURE = 0.0  # 0.0 = 确定性输出，1.0 = 更多随机性
```

## 🗄️ Neo4j 数据模型

### 节点（Entity）

| 属性   | 类型 | 说明                                      |
| ------ | ---- | ----------------------------------------- |
| `name` | str  | 实体名称（唯一键）                        |
| `type` | str  | 实体类型（人物/地点/组织/事件/概念/时间/物品） |

### 关系（RELATES）

| 属性          | 类型 | 说明                   |
| ------------- | ---- | ---------------------- |
| `relation`    | str  | 关系描述（如"工作于"） |
| `source_text` | str  | 产生该关系的原始对话   |

### Cypher 查询示例

在 Neo4j Browser (http://localhost:7474) 中执行：

```cypher
// 查看所有实体
MATCH (e:Entity) RETURN e LIMIT 25

// 查看所有关系
MATCH (a)-[r:RELATES]->(b) RETURN a, r, b LIMIT 25

// 查找某个实体的 2 度关系网络
MATCH (e:Entity {name: "张三"})-[r*1..2]-(other)
RETURN e, r, other

// 查找两个实体之间的最短路径
MATCH path = shortestPath(
  (a:Entity {name: "张三"})-[*]-(b:Entity {name: "字节跳动"})
)
RETURN path
```

## 🧪 测试

运行单元测试（需先安装 pytest）：

```bash
pip install pytest
pytest tests/
```

## 🐛 故障排除

### 无法连接到 Neo4j

**错误信息**：`ServiceUnavailable: Unable to retrieve routing information`

**解决方案**：
1. 确认 Neo4j 服务已启动：`docker ps` 或检查 Neo4j Desktop
2. 检查端口是否被占用：`netstat -an | grep 7687`
3. 验证连接地址：确保 `NEO4J_URI` 正确（默认 `bolt://localhost:7687`）

### 认证失败

**错误信息**：`AuthError: The client is unauthorized due to authentication failure`

**解决方案**：
1. 检查用户名和密码是否正确
2. Neo4j 首次登录后需要修改默认密码
3. 确保 `config.py` 或环境变量中的密码与 Neo4j 设置一致

### 实体提取不准确

**现象**：对话中明确提到的实体未被提取

**解决方案**：
1. 使用更清晰、结构化的语言描述事实
2. 调整 `config.py` 中的 `EXTRACT_PROMPT_TEMPLATE`
3. 尝试使用更强大的 LLM 模型
4. 检查 LLM 返回的原始 JSON（程序会在提取失败时打印）

### API 调用失败

**错误信息**：`OpenAI API error`

**解决方案**：
1. 检查 API Key 是否有效
2. 确认 API 额度是否充足
3. 验证 `BASE_URL` 是否正确
4. 检查网络连接

## 📚 API 文档

### Neo4jStore

```python
from neo4j_chatbot import Neo4jStore

with Neo4jStore() as store:
    # 保存实体和关系
    store.save(
        entities=[{"name": "张三", "type": "人物"}],
        relations=[{"source": "张三", "target": "北京", "relation": "居住于"}],
        source_text="张三住在北京"
    )

    # 搜索实体
    entities = store.search_entities("张三")

    # 获取关系
    relations = store.get_relations("张三")

    # 获取统计信息
    stats = store.get_stats()
```

### EntityExtractor

```python
from neo4j_chatbot import EntityExtractor

extractor = EntityExtractor()
entities, relations = extractor.extract("张三在北京工作")
```

### ChatBot

```python
from neo4j_chatbot import ChatBot, Neo4jStore

with Neo4jStore() as store:
    bot = ChatBot(store)
    bot.run()  # 启动交互式对话
```

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

## 📄 许可证

MIT License

## 🙏 致谢

- [Neo4j](https://neo4j.com/) - 图数据库
- [OpenAI](https://openai.com/) - API 接口标准
- [豆包](https://www.volcengine.com/product/doubao) - LLM 服务

## 📞 联系方式

如有问题或建议，请通过以下方式联系：

- 提交 Issue
- 发送邮件至：your.email@example.com
