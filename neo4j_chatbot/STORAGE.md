# 图谱数据存储位置说明

## 数据存储在哪里？

图谱数据存储在 **Neo4j 图数据库** 中，具体位置取决于你的 Neo4j 安装方式。

## 不同安装方式的数据位置

### 1. Docker 安装（推荐）

如果使用 Docker 运行 Neo4j：

```bash
docker run -d --name neo4j \
  -p 7474:7474 -p 7687:7687 \
  -e NEO4J_AUTH=neo4j/12345678 \
  neo4j:latest
```

**数据位置**：
- 容器内部：`/data`
- 宿主机：Docker 卷（匿名卷）

**查看数据位置**：
```bash
docker inspect neo4j | grep -A 10 "Mounts"
```

**持久化数据（推荐）**：
```bash
docker run -d --name neo4j \
  -p 7474:7474 -p 7687:7687 \
  -v D:/neo4j/data:/data \
  -v D:/neo4j/logs:/logs \
  -e NEO4J_AUTH=neo4j/12345678 \
  neo4j:latest
```

这样数据会保存在 `D:/neo4j/data` 目录。

### 2. Neo4j Desktop 安装

**数据位置**：
- Windows: `C:\Users\<用户名>\.Neo4jDesktop\relate-data\dbmss\<数据库ID>\data`
- macOS: `~/Library/Application Support/Neo4j Desktop/Application/relate-data/dbmss/<数据库ID>/data`
- Linux: `~/.config/Neo4j Desktop/Application/relate-data/dbmss/<数据库ID>/data`

### 3. Neo4j 服务器安装

**数据位置**：
- Windows: `C:\Program Files\Neo4j\<版本>\data`
- Linux: `/var/lib/neo4j/data`
- macOS: `/usr/local/var/neo4j/data`

## 数据结构

Neo4j 数据库中的数据结构：

```
数据库名称: neo4j (默认)
├── 节点 (Nodes)
│   └── Entity (标签)
│       ├── name: 实体名称
│       └── type: 实体类型
└── 关系 (Relationships)
    └── RELATES (类型)
        ├── relation: 关系描述
        └── source_text: 来源文本
```

## 查看数据的方式

### 1. 使用程序内置命令

```bash
python -X utf8 chat_bot.py
```

然后输入：
```
/提取记录
```

### 2. 使用 Neo4j Browser

访问 http://localhost:7474

登录后执行 Cypher 查询：

```cypher
// 查看所有实体
MATCH (e:Entity) RETURN e LIMIT 25

// 查看所有关系
MATCH (a:Entity)-[r:RELATES]->(b:Entity)
RETURN a.name, r.relation, b.name

// 统计数据
MATCH (e:Entity) RETURN count(e) AS 实体数量
MATCH ()-[r:RELATES]->() RETURN count(r) AS 关系数量
```

### 3. 使用 Neo4j 命令行

```bash
# 进入 Neo4j 容器
docker exec -it neo4j cypher-shell -u neo4j -p 12345678

# 执行查询
MATCH (e:Entity) RETURN e LIMIT 10;
```

## 数据备份

### 方法 1：导出为 Cypher 脚本

在 Neo4j Browser 中：

```cypher
// 导出所有数据
CALL apoc.export.cypher.all("backup.cypher", {})
```

### 方法 2：使用程序导出

```bash
python -X utf8 chat_bot.py
```

```
/提取记录 1000 > backup.txt
```

### 方法 3：Neo4j 数据库备份

```bash
# 停止 Neo4j
docker stop neo4j

# 备份数据目录
docker cp neo4j:/data ./neo4j_backup

# 重启 Neo4j
docker start neo4j
```

## 数据恢复

### 从备份恢复

```bash
# 停止 Neo4j
docker stop neo4j

# 恢复数据
docker cp ./neo4j_backup/. neo4j:/data

# 重启 Neo4j
docker start neo4j
```

### 清空数据库

在 Neo4j Browser 中：

```cypher
// 删除所有节点和关系
MATCH (n) DETACH DELETE n
```

或使用程序：

```bash
python -c "
from neo4j_chatbot.neo4j_store import Neo4jStore
from neo4j import GraphDatabase

with Neo4jStore() as store:
    with store._driver.session() as session:
        session.run('MATCH (n) DETACH DELETE n')
        print('数据库已清空')
"
```

## 数据迁移

### 从一个 Neo4j 迁移到另一个

1. **导出数据**：
```bash
/提取记录 10000 > export.txt
```

2. **在新环境中重新记录**：
```bash
# 解析 export.txt，提取实体和关系
# 使用 /记录 命令重新导入
```

或使用 Neo4j 的 dump/load 工具：

```bash
# 导出
docker exec neo4j neo4j-admin dump --database=neo4j --to=/backups/neo4j.dump

# 导入
docker exec neo4j neo4j-admin load --from=/backups/neo4j.dump --database=neo4j --force
```

## 常见问题

### Q: 数据会丢失吗？

A: 取决于安装方式：
- **Docker 匿名卷**：删除容器时会丢失
- **Docker 挂载卷**：数据持久化，不会丢失
- **Neo4j Desktop/服务器**：数据持久化

### Q: 如何确保数据不丢失？

A: 使用 Docker 挂载卷：

```bash
docker run -d --name neo4j \
  -p 7474:7474 -p 7687:7687 \
  -v D:/neo4j/data:/data \
  -e NEO4J_AUTH=neo4j/12345678 \
  neo4j:latest
```

### Q: 数据占用多少空间？

A: 查看数据大小：

```bash
# Docker
docker exec neo4j du -sh /data

# 本地安装
du -sh /var/lib/neo4j/data  # Linux
```

一般情况下：
- 1000 个实体 + 1000 条关系 ≈ 1-5 MB
- 10000 个实体 + 10000 条关系 ≈ 10-50 MB

### Q: 可以导出为其他格式吗？

A: 可以，Neo4j 支持导出为：
- CSV
- JSON
- GraphML
- Cypher 脚本

在 Neo4j Browser 中使用 APOC 插件导出。

## 推荐配置

**生产环境推荐配置**：

```bash
docker run -d --name neo4j \
  --restart=unless-stopped \
  -p 7474:7474 -p 7687:7687 \
  -v D:/neo4j/data:/data \
  -v D:/neo4j/logs:/logs \
  -v D:/neo4j/import:/var/lib/neo4j/import \
  -v D:/neo4j/plugins:/plugins \
  -e NEO4J_AUTH=neo4j/your_strong_password \
  -e NEO4J_dbms_memory_heap_initial__size=512m \
  -e NEO4J_dbms_memory_heap_max__size=2G \
  neo4j:latest
```

这样配置后：
- 数据持久化到 `D:/neo4j/data`
- 日志保存到 `D:/neo4j/logs`
- 容器重启后自动启动
- 内存限制合理
