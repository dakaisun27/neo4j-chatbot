# 如何使用 Web 版本

## 快速开始

### 1. 启动 Web 服务器

```bash
cd neo4j_chatbot
python web_app.py
```

或双击 `start_web.bat` (Windows)

### 2. 访问 Web 界面

打开浏览器访问：http://localhost:5000

### 3. 开始使用

界面分为三个区域：
- **左侧边栏**：知识图谱统计和操作按钮
- **中间区域**：对话消息显示
- **底部输入框**：输入消息和命令

## 功能使用

### 普通对话

直接在输入框输入消息：

```
你好
```

按回车或点击"发送"按钮，AI 会回复。

### 记录到知识图谱

使用 `/记录` 命令：

```
/记录 张三是一名软件工程师，在北京的字节跳动工作
```

AI 会提取实体和关系，并显示：
```
✅ 已记录！提取到 4 个实体，3 条关系
实体: 张三[人物], 软件工程师[概念], 北京[地点], 字节跳动[组织]
```

### 创建文件 ⭐

使用 `写个文件` 命令：

```
写个文件 test.txt
```

AI 会创建文件并显示：
```
✅ 已成功创建文件 'test.txt'
路径: D:\claudecode\dtclaw\neo4j_chatbot\test.txt
```

**支持的文件格式**：
- 文本文件：.txt, .md, .log
- 代码文件：.py, .js, .java, .cpp
- 配置文件：.json, .yaml, .xml, .ini
- 其他任意格式

### 查看知识图谱

点击左侧边栏的 **"📋 查看图谱"** 按钮。

弹窗会显示：
- **实体列表**：按类型分组
- **关系列表**：显示关系和来源文本

### 清空对话

点击左侧边栏的 **"🗑️ 清空对话"** 按钮。

注意：这只清空对话历史，不会删除图谱数据。

## 完整使用示例

### 示例 1：创建项目文件

```
1. 输入: 写个文件 README.md
   AI: ✅ 已成功创建文件 'README.md'

2. 输入: 写个文件 main.py
   AI: ✅ 已成功创建文件 'main.py'

3. 输入: 写个文件 config.json
   AI: ✅ 已成功创建文件 'config.json'
```

### 示例 2：构建知识图谱

```
1. 输入: /记录 张三是项目经理，负责产品开发
   AI: ✅ 已记录！提取到 3 个实体，2 条关系

2. 输入: /记录 李四是张三的下属，负责前端开发
   AI: ✅ 已记录！提取到 3 个实体，2 条关系

3. 点击 "查看图谱" 查看整体结构
```

### 示例 3：混合使用

```
1. 输入: 我需要创建一个 Python 项目
   AI: [给出建议]

2. 输入: 写个文件 app.py
   AI: ✅ 已成功创建文件 'app.py'

3. 输入: /记录 创建了 Python 应用程序 app.py
   AI: ✅ 已记录！

4. 点击 "查看图谱" 查看记录
```

## 快捷键

- **Enter** - 发送消息
- **Esc** - 关闭弹窗

## 界面说明

### 左侧边栏

**知识图谱统计**：
- 实体数量：实时显示
- 关系数量：实时显示
- 每 5 秒自动更新

**操作按钮**：
- 📋 查看图谱 - 查看所有实体和关系
- 🗑️ 清空对话 - 清空当前会话

### 消息区域

**消息类型**：
- 蓝色气泡（右侧）- 你的消息
- 白色气泡（左侧）- AI 的回复
- 黄色横幅（居中）- 系统提示

**消息功能**：
- 自动滚动到最新消息
- 支持多行文本显示
- 保留对话历史

### 输入区域

**输入框**：
- 支持任意长度文本
- 按 Enter 发送
- 自动清空已发送内容

**命令提示**：
- 显示可用命令
- 提供使用示例

## 常见问题

### Q: 如何访问 Web 界面？

A: 启动服务器后，访问 http://localhost:5000

### Q: 创建的文件在哪里？

A: 在程序运行的目录，AI 会显示完整路径。

### Q: 可以创建子目录中的文件吗？

A: 目前不支持，只能在当前目录创建。

### Q: 文件已存在会怎样？

A: 会被覆盖为空文件。

### Q: 如何停止 Web 服务器？

A: 在终端按 Ctrl+C。

### Q: 可以远程访问吗？

A: 可以，服务器监听 0.0.0.0，可通过 IP 访问。

### Q: 支持多用户吗？

A: 支持多个浏览器同时访问，每个会话独立。

### Q: 数据会丢失吗？

A: 对话历史在会话中保留，图谱数据持久化在 Neo4j。

## 性能优化

### 提高响应速度

1. 使用本地 Neo4j（不要用远程）
2. 限制提取数量（/提取记录 10）
3. 定期清理无用数据

### 减少资源占用

1. 关闭 Debug 模式（生产环境）
2. 使用 Gunicorn 代替 Flask 开发服务器
3. 启用缓存

## 高级功能

### 自定义端口

编辑 `web_app.py` 最后一行：

```python
app.run(host='0.0.0.0', port=8080, debug=True)
```

### 启用 HTTPS

使用 Nginx 反向代理：

```nginx
server {
    listen 443 ssl;
    server_name your-domain.com;

    location / {
        proxy_pass http://localhost:5000;
    }
}
```

### 添加身份验证

安装 Flask-HTTPAuth：

```bash
pip install Flask-HTTPAuth
```

修改 `web_app.py`：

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

## 故障排除

### 端口被占用

```
Error: Address already in use
```

解决：修改端口或关闭占用进程

### 无法连接 Neo4j

```
Error: Unable to connect to Neo4j
```

解决：
1. 确认 Neo4j 已启动
2. 检查 config.py 配置
3. 测试连接

### 页面无法加载

检查：
1. 服务器是否启动
2. 浏览器控制台错误
3. 防火墙设置

### 文件创建失败

检查：
1. 文件名是否合法
2. 目录是否有写权限
3. 磁盘空间是否充足

## 更多帮助

- 完整文档：[README.md](README.md)
- Web 指南：[WEB_GUIDE.md](WEB_GUIDE.md)
- 测试报告：[WEB_TEST_REPORT.md](WEB_TEST_REPORT.md)
- 写文件功能：[FILE_CREATION.md](FILE_CREATION.md)
