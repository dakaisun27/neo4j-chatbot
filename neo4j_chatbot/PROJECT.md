# Neo4j 对话机器人 - 完整项目说明

## 项目概述

一个集成 Neo4j 知识图谱的 AI 对话助手，支持 Web 界面和终端两种使用方式。

## 项目结构

```
neo4j_chatbot/
├── __init__.py              # 包初始化
├── config.py                # 配置管理
├── neo4j_store.py           # Neo4j 数据库操作
├── entity_extractor.py      # 实体关系提取
├── chat_bot.py              # 终端对话机器人
├── main.py                  # 终端入口
├── web_app.py               # Web 服务器 ⭐ 新增
├── manage_data.py           # 数据管理工具
├── templates/
│   └── index.html           # Web 界面 ⭐ 新增
├── static/                  # 静态资源（预留）
├── requirements.txt         # Python 依赖
├── .env.example             # 环境变量示例
├── start_web.bat            # Windows 启动脚本 ⭐ 新增
├── README.md                # 主文档
├── QUICKSTART.md            # 快速入门
├── USAGE.md                 # 使用示例
├── STORAGE.md               # 存储说明
├── WEB_GUIDE.md             # Web 界面指南 ⭐ 新增
└── 数据存储说明.md          # 中文存储指南
```

## 两种使用方式

### 1. Web 界面（推荐）

**启动方式**：
```bash
python web_app.py
# 或双击 start_web.bat (Windows)
```

**访问地址**：http://localhost:5000

**优点**：
- ✅ 现代化的图形界面
- ✅ 实时统计显示
- ✅ 图谱内容可视化
- ✅ 多设备访问
- ✅ 更友好的交互体验

**适用场景**：
- 日常使用
- 演示展示
- 团队协作
- 远程访问

### 2. 终端命令行

**启动方式**：
```bash
python -X utf8 chat_bot.py
# 或
python main.py
```

**优点**：
- ✅ 轻量级
- ✅ 快速启动
- ✅ 适合脚本化
- ✅ 服务器环境友好

**适用场景**：
- 开发调试
- 自动化脚本
- SSH 远程操作
- 资源受限环境

## 核心功能对比

| 功能 | Web 界面 | 终端命令行 |
|------|---------|-----------|
| AI 对话 | ✅ | ✅ |
| /记录 命令 | ✅ | ✅ |
| /提取记录 | ✅ (按钮) | ✅ |
| 实时统计 | ✅ | ❌ |
| 图形化展示 | ✅ | ❌ |
| 多会话支持 | ✅ | ❌ |
| 历史记录 | ✅ | ❌ |
| 远程访问 | ✅ | ❌ |

## 快速开始

### 最简单的方式

1. **安装依赖**
   ```bash
   pip install -r requirements.txt
   ```

2. **启动 Neo4j**
   ```bash
   docker run -d --name neo4j \
     -p 7474:7474 -p 7687:7687 \
     -e NEO4J_AUTH=neo4j/12345678 \
     neo4j:latest
   ```

3. **修改配置**
   编辑 `config.py`，设置 `NEO4J_PASSWORD = "12345678"`

4. **启动 Web 界面**
   ```bash
   python web_app.py
   ```

5. **访问**
   打开浏览器访问 http://localhost:5000

## 使用示例

### Web 界面使用

1. **普通对话**
   ```
   输入: 你好
   AI: 你好呀😊！请问有什么我能帮你的？
   ```

2. **记录知识**
   ```
   输入: /记录 张三是一名软件工程师，在北京的字节跳动工作
   AI: ✅ 已记录！提取到 4 个实体，3 条关系
   ```

3. **查看图谱**
   点击侧边栏 "📋 查看图谱" 按钮

### 终端使用

```bash
$ python -X utf8 chat_bot.py

欢迎来到AI对话助手！
特殊命令：
  /记录 <内容>       - 将内容存入知识图谱
  /提取记录 [数量]   - 从图谱中提取并显示实体关系
  exit / quit        - 退出程序

你: /记录 李四是张三的同事
AI助手: 已记录！提取到 2 个实体，1 条关系
  实体: 李四[人物], 张三[人物]
  关系: 李四->张三

你: /提取记录 10
AI助手: 从图谱中提取到 10 个实体，7 条关系
...
```

## 数据管理

### 使用管理工具

```bash
python -X utf8 manage_data.py
```

功能菜单：
1. 查看数据统计
2. 导出数据 (JSON)
3. 导出数据 (文本)
4. 清空数据库
5. 查看存储位置

### 数据存储位置

图谱数据存储在 Neo4j 数据库中：
- Docker: 容器内 `/data` 目录
- Neo4j Desktop: 用户数据目录
- 服务器安装: `/var/lib/neo4j/data`

详细说明：[STORAGE.md](STORAGE.md)

## API 接口

Web 应用提供 REST API：

```bash
# 对话
POST /api/chat
{"message": "你好", "session_id": "xxx"}

# 记录
POST /api/record
{"content": "张三在北京工作"}

# 提取
GET /api/extract?limit=50

# 统计
GET /api/stats

# 清空会话
POST /api/clear
{"session_id": "xxx"}
```

详细文档：[WEB_GUIDE.md](WEB_GUIDE.md)

## 配置说明

### 环境变量

```bash
# LLM API
export DOUBAO_API_KEY=your_api_key
export DOUBAO_BASE_URL=https://ark.cn-beijing.volces.com/api/v3

# Neo4j
export NEO4J_URI=bolt://localhost:7687
export NEO4J_USER=neo4j
export NEO4J_PASSWORD=your_password
```

### 配置文件

编辑 `config.py`：

```python
# LLM 配置
API_KEY = "your_api_key"
CHAT_MODEL = "doubao-seed-2-0-code-preview-260215"

# Neo4j 配置
NEO4J_URI = "bolt://localhost:7687"
NEO4J_PASSWORD = "your_password"
```

## 部署建议

### 开发环境

```bash
# 直接运行
python web_app.py
```

### 生产环境

```bash
# 使用 Gunicorn
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 web_app:app

# 或使用 uWSGI
pip install uwsgi
uwsgi --http :5000 --wsgi-file web_app.py --callable app
```

### Docker 部署

```dockerfile
FROM python:3.10-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

EXPOSE 5000
CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:5000", "web_app:app"]
```

### Nginx 反向代理

```nginx
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://localhost:5000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    }
}
```

## 故障排除

### Web 界面无法访问

1. 检查端口是否被占用
2. 确认 Flask 已正确安装
3. 查看控制台错误信息

### Neo4j 连接失败

1. 确认 Neo4j 已启动
2. 检查连接配置
3. 测试连接：`python -c "from neo4j_store import Neo4jStore; Neo4jStore().get_stats()"`

### 实体提取不准确

1. 使用更清晰的语言描述
2. 调整 `config.py` 中的提示词
3. 尝试更强大的 LLM 模型

## 性能优化

### 1. 使用缓存

```python
from flask_caching import Cache
cache = Cache(app, config={'CACHE_TYPE': 'simple'})
```

### 2. 异步处理

对耗时操作使用后台任务

### 3. 数据库连接池

Neo4j 驱动自带连接池，无需额外配置

### 4. 前端优化

- 启用 gzip 压缩
- 使用 CDN 加载静态资源
- 实现懒加载

## 扩展功能

### 可以添加的功能

1. **用户认证系统**
   - 登录/注册
   - 权限管理
   - 多用户隔离

2. **图谱可视化**
   - D3.js 力导向图
   - Cytoscape.js 网络图
   - ECharts 关系图

3. **导出功能**
   - PDF 报告
   - Excel 表格
   - GraphML 格式

4. **高级搜索**
   - 全文搜索
   - 图遍历查询
   - 路径查找

5. **数据分析**
   - 实体统计
   - 关系分析
   - 趋势图表

## 文档索引

- 📘 [README.md](README.md) - 主文档
- 🚀 [QUICKSTART.md](QUICKSTART.md) - 快速入门
- 📖 [USAGE.md](USAGE.md) - 使用示例
- 🌐 [WEB_GUIDE.md](WEB_GUIDE.md) - Web 界面指南
- 💾 [STORAGE.md](STORAGE.md) - 存储说明
- 🇨🇳 [数据存储说明.md](数据存储说明.md) - 中文存储指南

## 技术栈

- **后端**: Python 3.8+, Flask
- **数据库**: Neo4j 5.0+
- **LLM**: 豆包 API (OpenAI 兼容)
- **前端**: HTML5, CSS3, JavaScript (原生)

## 许可证

MIT License

## 联系方式

如有问题或建议，请提交 Issue。
