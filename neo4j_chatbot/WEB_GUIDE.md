# Web 界面使用说明

## 快速启动

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 启动 Web 服务

```bash
cd neo4j_chatbot
python web_app.py
```

### 3. 访问界面

打开浏览器访问：http://localhost:5000

## 功能介绍

### 主界面布局

```
┌─────────────────────────────────────────────────┐
│  侧边栏              │  主对话区域              │
│  ┌─────────────┐    │  ┌──────────────────┐   │
│  │ 知识图谱    │    │  │  AI 对话助手     │   │
│  │ 统计信息    │    │  ├──────────────────┤   │
│  │             │    │  │                  │   │
│  │ 实体: 29    │    │  │  对话消息区域    │   │
│  │ 关系: 23    │    │  │                  │   │
│  │             │    │  │                  │   │
│  ├─────────────┤    │  ├──────────────────┤   │
│  │ 查看图谱    │    │  │  输入框          │   │
│  │ 清空对话    │    │  └──────────────────┘   │
│  └─────────────┘    │                          │
└─────────────────────────────────────────────────┘
```

### 核心功能

#### 1. AI 对话

在输入框中输入消息，与 AI 进行自然对话：

```
你: 你好
AI: 你好呀😊！请问有什么我能帮你的？
```

#### 2. 记录到知识图谱

使用 `/记录` 命令将内容存入图谱：

```
你: /记录 张三是一名软件工程师，在北京的字节跳动工作
AI: ✅ 已记录！提取到 4 个实体，3 条关系
    实体: 张三[人物], 软件工程师[概念], 北京[地点], 字节跳动[组织]
```

#### 3. 查看知识图谱

点击侧边栏的 **"📋 查看图谱"** 按钮，弹窗显示：
- 所有实体（按类型分组）
- 所有关系（含来源文本）

#### 4. 实时统计

侧边栏实时显示：
- 实体数量
- 关系数量

每 5 秒自动更新。

#### 5. 清空对话

点击 **"🗑️ 清空对话"** 按钮清空当前会话历史。

注意：这只清空对话，不会删除图谱数据。

## API 接口

Web 应用提供以下 REST API：

### 1. 对话接口

```http
POST /api/chat
Content-Type: application/json

{
  "message": "你好",
  "session_id": "web_123456"
}
```

响应：
```json
{
  "reply": "你好呀😊！",
  "session_id": "web_123456"
}
```

### 2. 记录接口

```http
POST /api/record
Content-Type: application/json

{
  "content": "张三在北京工作"
}
```

响应：
```json
{
  "success": true,
  "entity_count": 2,
  "relation_count": 1,
  "entities": [...],
  "relations": [...]
}
```

### 3. 提取接口

```http
GET /api/extract?limit=50
```

响应：
```json
{
  "entity_count": 29,
  "relation_count": 23,
  "entities": [...],
  "relations": [...],
  "entity_by_type": {...}
}
```

### 4. 统计接口

```http
GET /api/stats
```

响应：
```json
{
  "entity_count": 29,
  "relation_count": 23
}
```

### 5. 清空会话

```http
POST /api/clear
Content-Type: application/json

{
  "session_id": "web_123456"
}
```

## 配置选项

### 修改端口

编辑 `web_app.py` 最后一行：

```python
app.run(host='0.0.0.0', port=5000, debug=True)
# 改为
app.run(host='0.0.0.0', port=8080, debug=True)
```

### 生产环境部署

使用 Gunicorn 或 uWSGI：

```bash
# 安装 Gunicorn
pip install gunicorn

# 启动服务
gunicorn -w 4 -b 0.0.0.0:5000 web_app:app
```

### 启用 HTTPS

使用 Nginx 反向代理：

```nginx
server {
    listen 443 ssl;
    server_name your-domain.com;

    ssl_certificate /path/to/cert.pem;
    ssl_certificate_key /path/to/key.pem;

    location / {
        proxy_pass http://localhost:5000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

## 使用技巧

### 1. 批量记录

连续使用 `/记录` 命令快速构建知识网络：

```
/记录 张三在字节跳动工作
/记录 李四是张三的同事
/记录 王五是张三的领导
/记录 字节跳动总部在北京
```

然后点击 "查看图谱" 查看整体结构。

### 2. 混合使用

可以先对话了解信息，再记录：

```
你: 张三是做什么的？
AI: [回复]

你: /记录 张三是软件工程师
AI: ✅ 已记录！
```

### 3. 快捷键

- `Enter` - 发送消息
- `Esc` - 关闭弹窗（查看图谱）

## 故障排除

### 端口被占用

```
Error: Address already in use
```

解决方法：
1. 修改端口号
2. 或关闭占用 5000 端口的程序

### 无法连接 Neo4j

```
Error: Unable to connect to Neo4j
```

解决方法：
1. 确认 Neo4j 已启动
2. 检查 `config.py` 中的连接配置
3. 测试连接：`python -c "from neo4j_store import Neo4jStore; Neo4jStore().get_stats()"`

### 页面无法加载

检查：
1. `templates/index.html` 文件是否存在
2. Flask 是否正确安装
3. 浏览器控制台是否有错误

## 安全建议

### 生产环境

1. **关闭 Debug 模式**：
   ```python
   app.run(host='0.0.0.0', port=5000, debug=False)
   ```

2. **添加身份验证**：
   ```python
   from flask_httpauth import HTTPBasicAuth
   auth = HTTPBasicAuth()

   @auth.verify_password
   def verify_password(username, password):
       return username == 'admin' and password == 'secret'

   @app.route('/')
   @auth.login_required
   def index():
       return render_template('index.html')
   ```

3. **限制访问 IP**：
   ```python
   from flask import request, abort

   ALLOWED_IPS = ['127.0.0.1', '192.168.1.100']

   @app.before_request
   def limit_remote_addr():
       if request.remote_addr not in ALLOWED_IPS:
           abort(403)
   ```

4. **使用 HTTPS**

5. **设置 CORS 白名单**：
   ```python
   CORS(app, origins=['https://your-domain.com'])
   ```

## 性能优化

### 1. 使用 Redis 存储会话

```python
from flask_session import Session
import redis

app.config['SESSION_TYPE'] = 'redis'
app.config['SESSION_REDIS'] = redis.from_url('redis://localhost:6379')
Session(app)
```

### 2. 启用缓存

```python
from flask_caching import Cache

cache = Cache(app, config={'CACHE_TYPE': 'simple'})

@app.route('/api/stats')
@cache.cached(timeout=10)
def stats():
    return jsonify(store.get_stats())
```

### 3. 异步处理

对于耗时操作，使用后台任务：

```python
from threading import Thread

def async_record(content):
    entities, relations = extractor.extract(content)
    store.save(entities, relations, content)

@app.route('/api/record', methods=['POST'])
def record():
    content = request.json.get('content')
    Thread(target=async_record, args=(content,)).start()
    return jsonify({'success': True, 'message': '正在处理...'})
```

## 扩展功能

### 添加用户系统

### 导出功能

### 可视化图谱

可以集成 D3.js 或 Cytoscape.js 实现图谱可视化。

## 更多信息

- 主文档：[README.md](README.md)
- 终端版本：`python -X utf8 chat_bot.py`
- 数据管理：`python -X utf8 manage_data.py`
