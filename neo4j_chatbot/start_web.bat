@echo off
chcp 65001 >nul
echo ============================================================
echo Neo4j 对话机器人 - Web 界面
echo ============================================================
echo.
echo 正在启动 Web 服务...
echo.

cd /d "%~dp0"
python web_app.py

pause
