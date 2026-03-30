# AI对话助手 + Neo4j知识图谱

这是一个增强版的AI对话助手，能够自动将对话内容提取为实体和关系，并存储到Neo4j图数据库中。

## 功能特点

- 💬 与AI进行自然对话
- 🧠 自动提取对话中的实体（人物、地点、事件、概念等）
- 🔗 自动识别实体之间的关系
- 📊 将知识存储到Neo4j图数据库
- 🔍 查询已存储的实体和关系

## 安装步骤

### 1. 安装Neo4j

**Windows:**
- 下载 Neo4j Desktop: https://neo4j.com/download/
- 安装并创建一个新数据库
- 启动数据库，记住用户名和密码（默认用户名是 neo4j）

**或使用Docker:**
```bash
docker run -d \
  --name neo4j \
  -p 7474:7474 -p 7687:7687 \
  -e NEO4J_AUTH=neo4j/password \
  neo4j:latest
```

### 2. 安装Python依赖

```bash
pip install -r requirements_neo4j.txt
```

### 3. 配置

编辑 `doubaoclaw_neo4j.py` 文件，修改以下配置：

```python
# API配置（如果需要）
API_KEY = "你的API密钥"

# Neo4j配置
NEO4J_URI = "bolt://localhost:7687"
NEO4J_USER = "neo4j"
NEO4J_PASSWORD = "你的Neo4j密码"
```

## 使用方法

### 启动程序

```bash
python doubaoclaw_neo4j.py
```

### 对话示例

```
你: 张三是一名软件工程师，他在北京工作
AI助手: 好的，我了解了。张三是一名软件工程师，在北京工作。
[已存储] 3个实体, 2个关系

你: 查询实体 张三
AI助手: 找到 1 个实体：
  - 张三 (人物)

你: 查询关系 张三
AI助手: 找到 2 个关系：
  - 张三 --[职业是]--> 软件工程师
  - 张三 --[工作地点在]--> 北京
```

### 特殊命令

- `查询实体 <关键词>` - 搜索包含关键词的实体
- `查询关系 <实体名>` - 查看某个实体的所有关系
- `exit` 或 `quit` - 退出程序

## 工作原理

1. **对话**: 用户与AI进行自然对话
2. **提取**: 使用LLM分析对话内容，提取实体和关系
3. **存储**: 将实体作为节点、关系作为边存入Neo4j
4. **查询**: 可以随时查询已存储的知识图谱

## Neo4j数据结构

### 节点（Entity）
- `name`: 实体名称
- `type`: 实体类型（人物/地点/事件/概念/组织/时间/物品）

### 关系（RELATES）
- `relation`: 关系描述
- `source_text`: 原始对话内容

## 在Neo4j Browser中查询

访问 http://localhost:7474 打开Neo4j Browser，可以使用Cypher查询：

```cypher
// 查看所有实体
MATCH (e:Entity) RETURN e LIMIT 25

// 查看所有关系
MATCH (a)-[r]->(b) RETURN a, r, b LIMIT 25

// 查找特定实体的关系网络
MATCH (e:Entity {name: "张三"})-[r*1..2]-(other)
RETURN e, r, other
```

## 注意事项

- 确保Neo4j数据库已启动
- 首次运行时会自动创建数据库结构
- 实体提取的准确性取决于LLM的能力
- 建议使用清晰、结构化的语言描述事实

## 故障排除

**连接Neo4j失败:**
- 检查Neo4j是否已启动
- 确认URI、用户名、密码是否正确
- 检查防火墙是否阻止了7687端口

**实体提取不准确:**
- 尝试使用更明确的语言描述
- 可以调整 `EXTRACT_PROMPT` 中的提示词
