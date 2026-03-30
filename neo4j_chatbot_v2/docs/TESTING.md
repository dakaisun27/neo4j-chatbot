# 启动和测试指南

## 快速启动命令

### Windows 系统

#### 方式 1：使用批处理文件
```cmd
# 双击运行
test.bat

# 或在命令行运行
cd d:\claudecode\dtclaw\neo4j_chatbot_v2
test.bat
```

#### 方式 2：直接命令
```cmd
# 终端版本
cd d:\claudecode\dtclaw\neo4j_chatbot_v2
python -X utf8 run_cli.py

# Web 版本
cd d:\claudecode\dtclaw\neo4j_chatbot_v2
python run_web.py
```

### Linux/macOS 系统

#### 方式 1：使用 Shell 脚本
```bash
cd /path/to/neo4j_chatbot_v2
chmod +x test.sh
./test.sh
```

#### 方式 2：直接命令
```bash
# 终端版本
cd /path/to/neo4j_chatbot_v2
python run_cli.py

# Web 版本
python run_web.py
```

## 完整测试流程

### 1. 终端版本测试

```bash
cd d:/claudecode/dtclaw/neo4j_chatbot_v2
python -X utf8 run_cli.py
```

**测试内容**：
```
你: hello
AI: Hello呀😊！有什么我能帮到你的吗？

你: 写个文件 test.txt
AI: ✅ 已成功创建文件 'test.txt'
    路径: D:\claudecode\dtclaw\neo4j_chatbot_v2\test.txt

你: /记录 张三在模块化项目工作
AI: 已记录！提取到 2 个实体，1 条关系

你: /提取记录 5
AI: [显示图谱内容]

你: exit
AI: 再见！
```

### 2. Web 版本测试

```bash
cd d:/claudecode/dtclaw/neo4j_chatbot_v2
python run_web.py
```

**访问**：http://localhost:5000

**测试内容**：
1. 在输入框输入 "hello"
2. 输入 "写个文件 web_test.txt"
3. 输入 "/记录 李四在 Web 界面测试"
4. 点击 "查看图谱" 按钮

### 3. 功能对比测试

**旧版本**：
```bash
cd d:/claudecode/dtclaw/neo4j_chatbot
python -X utf8 chat_bot.py
```

**新版本**：
```bash
cd d:/claudecode/dtclaw/neo4j_chatbot_v2
python -X utf8 run_cli.py
```

**对比项**：
- ✅ 启动速度
- ✅ 对话功能
- ✅ 写文件功能
- ✅ 知识图谱功能
- ✅ 界面友好度

## 常见问题

### Q: 启动失败怎么办？

**检查依赖**：
```bash
pip install -r requirements.txt
```

**检查 Neo4j**：
```bash
# 确认 Neo4j 已启动
docker ps | grep neo4j
```

**检查配置**：
```bash
# 查看配置文件
cat config/settings.py
```

### Q: 编码错误怎么办？

**Windows 用户必须使用 `-X utf8` 参数**：
```bash
python -X utf8 run_cli.py
```

或设置环境变量：
```cmd
set PYTHONUTF8=1
python run_cli.py
```

### Q: 如何切换版本？

**使用旧版本**：
```bash
cd d:/claudecode/dtclaw/neo4j_chatbot
python -X utf8 chat_bot.py
```

**使用新版本**：
```bash
cd d:/claudecode/dtclaw/neo4j_chatbot_v2
python -X utf8 run_cli.py
```

### Q: Web 版本端口被占用？

修改 `run_web.py` 最后一行：
```python
app.run(host='0.0.0.0', port=8080, debug=True)  # 改为 8080
```

## 性能测试

### 启动时间对比

```bash
# 旧版本
time python -X utf8 chat_bot.py <<< "exit"

# 新版本
time python -X utf8 run_cli.py <<< "exit"
```

### 功能测试

```bash
# 创建 10 个文件
for i in {1..10}; do
    echo "写个文件 test_$i.txt" | python -X utf8 run_cli.py
done

# 清理测试文件
rm test_*.txt
```

## 自动化测试脚本

### 创建测试脚本

```bash
# test_all.sh
#!/bin/bash

echo "测试 1: 基本对话"
echo "hello" | python -X utf8 run_cli.py | grep "Hello"

echo "测试 2: 文件创建"
echo "写个文件 auto_test.txt" | python -X utf8 run_cli.py
[ -f auto_test.txt ] && echo "✅ 通过" || echo "❌ 失败"
rm -f auto_test.txt

echo "测试 3: 知识图谱"
echo "/记录 自动化测试" | python -X utf8 run_cli.py | grep "已记录"

echo "所有测试完成！"
```

### 运行测试

```bash
chmod +x test_all.sh
./test_all.sh
```

## 开发调试

### 查看模块导入

```bash
python -c "
import sys
sys.path.insert(0, '.')
from core import Neo4jStore, ChatClient, EntityExtractor, FileManager
print('✅ 所有核心模块导入成功')
"
```

### 测试单个模块

```bash
# 测试文件管理器
python -c "
import sys
sys.path.insert(0, '.')
from core.file_ops import FileManager
fm = FileManager()
success, path, error = fm.create_file('module_test.txt')
print(f'创建文件: {success}, 路径: {path}')
import os
os.remove('module_test.txt') if success else None
"
```

## 生产环境部署

### 使用 Gunicorn（推荐）

```bash
# 安装 Gunicorn
pip install gunicorn

# 启动 Web 服务
cd d:/claudecode/dtclaw/neo4j_chatbot_v2
gunicorn -w 4 -b 0.0.0.0:5000 web.app:app
```

### 使用 Supervisor 守护进程

```ini
[program:neo4j_chatbot]
directory=/path/to/neo4j_chatbot_v2
command=python run_web.py
autostart=true
autorestart=true
```

## 总结

### 启动命令速查

| 版本 | 终端命令 | Web 命令 |
|------|---------|---------|
| 旧版本 | `python -X utf8 chat_bot.py` | `python web_app.py` |
| 新版本 | `python -X utf8 run_cli.py` | `python run_web.py` |

### 推荐使用

- **学习/测试**：两个版本都可以
- **生产环境**：推荐新版本（模块化）
- **团队协作**：推荐新版本（模块化）
- **快速开发**：旧版本（扁平结构）

两个版本功能完全相同，选择适合你的！
