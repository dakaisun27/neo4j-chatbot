# 快速启动指南

## 一键启动命令

### Windows

```cmd
cd d:\claudecode\dtclaw\neo4j_chatbot_v2
python -X utf8 run_cli.py
```

### Linux/macOS

```bash
cd /path/to/neo4j_chatbot_v2
python run_cli.py
```

## Web 版本

```bash
cd d:\claudecode\dtclaw\neo4j_chatbot_v2
python run_web.py
```

访问：http://localhost:5000

## 测试命令

```bash
# 进入项目目录
cd d:\claudecode\dtclaw\neo4j_chatbot_v2

# 启动并测试
python -X utf8 run_cli.py
```

**输入测试**：
```
hello
写个文件 test.txt
exit
```

## 完整测试

```bash
cd d:\claudecode\dtclaw\neo4j_chatbot_v2

# 自动化测试
python -X utf8 run_cli.py <<EOF
hello
写个文件 test_v2.txt
exit
EOF

# 验证文件
ls -lh test_v2.txt
rm test_v2.txt
```

## 对比两个版本

**旧版本（扁平结构）**：
```bash
cd d:\claudecode\dtclaw\neo4j_chatbot
python -X utf8 chat_bot.py
```

**新版本（模块化结构）**：
```bash
cd d:\claudecode\dtclaw\neo4j_chatbot_v2
python -X utf8 run_cli.py
```

## 功能测试

1. **对话测试**：输入 "hello"
2. **文件创建**：输入 "写个文件 test.txt"
3. **知识图谱**：输入 "/记录 测试内容"
4. **查看图谱**：输入 "/提取记录 5"
5. **退出**：输入 "exit"

## 注意事项

⚠️ **Windows 用户必须加 `-X utf8` 参数**

✅ 正确：`python -X utf8 run_cli.py`
❌ 错误：`python run_cli.py`

## 更多信息

- 完整文档：[TESTING.md](TESTING.md)
- 架构说明：[ARCHITECTURE.md](ARCHITECTURE.md)
- 版本对比：[COMPARISON.md](COMPARISON.md)
