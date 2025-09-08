@echo off
chcp 65001 >nul

:: 切换到脚本所在目录
cd /d "%~dp0"

echo 查看IMC自动登录服务日志...
python service_manager.py logs
pause
