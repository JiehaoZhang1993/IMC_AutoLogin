@echo off
chcp 65001 >nul

:: 切换到脚本所在目录
cd /d "%~dp0"

echo 停止IMC自动登录服务...
python service_manager.py stop
pause
