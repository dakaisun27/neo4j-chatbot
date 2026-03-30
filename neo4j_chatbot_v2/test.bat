@echo off
chcp 65001 >nul
echo ==========================================
echo Neo4j 对话机器人 v2.0 - 模块化版本测试
echo ==========================================
echo.

cd /d "%~dp0"

echo 1. 测试终端版本...
echo -------------------------------------------
python -X utf8 run_cli.py
echo.

echo 2. 启动 Web 版本
echo -------------------------------------------
echo 按 Ctrl+C 停止服务
python run_web.py

pause
