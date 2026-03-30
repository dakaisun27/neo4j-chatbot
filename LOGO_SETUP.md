# DTclaw Logo 设置说明

## 需要做的事情

将您提供的 DTclaw logo 图片保存到以下两个位置：

1. **旧版本（neo4j_chatbot）**：
   ```
   d:\claudecode\dtclaw\neo4j_chatbot\web\static\logo.png
   ```

2. **新版本（neo4j_chatbot_v2）**：
   ```
   d:\claudecode\dtclaw\neo4j_chatbot_v2\web\static\logo.png
   ```

## 操作步骤

1. 将您的 DTclaw logo 图片（青色的那个带爪子的图标）保存为 `logo.png`
2. 复制到上述两个 `static` 文件夹中
3. 重启 web 服务

## 已完成的代码修改

✅ 已在两个版本的 HTML 中添加：
- 浏览器标签页图标（favicon）
- Header 区域的 logo
- 侧边栏顶部的 logo

## 启动命令

**旧版本**：
```bash
cd d:\claudecode\dtclaw\neo4j_chatbot
python web_app.py
```

**新版本**：
```bash
cd d:\claudecode\dtclaw\neo4j_chatbot_v2
python run_web.py
```

访问 http://localhost:5000 即可看到带 logo 的界面。
