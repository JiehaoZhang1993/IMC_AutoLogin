@echo off
chcp 65001 >nul

:: 切换到脚本所在目录
cd /d "%~dp0"

echo ======================================
echo IMC自动登录服务 - 安装脚本
echo ======================================
echo 当前目录: %CD%
echo.

:: 检查管理员权限
net session >nul 2>&1
if %errorlevel% neq 0 (
    echo 错误: 需要管理员权限！
    echo 请右键点击此脚本，选择"以管理员身份运行"
    pause
    exit /b 1
)

:: 检查必要文件是否存在
echo 正在检查项目文件...
if not exist "requirements.txt" (
    echo 错误: 未找到 requirements.txt 文件！
    echo 请确保在项目根目录中运行此脚本
    pause
    exit /b 1
)

if not exist "service_manager.py" (
    echo 错误: 未找到 service_manager.py 文件！
    echo 请确保在项目根目录中运行此脚本
    pause
    exit /b 1
)

if not exist "imc_service.py" (
    echo 错误: 未找到 imc_service.py 文件！
    echo 请确保在项目根目录中运行此脚本
    pause
    exit /b 1
)

if not exist "config.ini" (
    echo 警告: 未找到 config.ini 文件！
    echo 请确保配置文件存在并包含正确的用户名密码
    echo.
)

echo ✓ 项目文件检查完成

echo 正在检查Python环境...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo 错误: 未找到Python！请先安装Python 3.6或更高版本
    pause
    exit /b 1
)
echo ✓ Python环境检查完成

echo 正在安装Python依赖包...
python -m pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo 警告: 依赖包安装可能有问题，但继续安装服务...
)

echo 正在安装Windows服务...
python service_manager.py install
if %errorlevel% equ 0 (
    echo.
    echo ✓ 服务安装成功！
    echo.
    echo 使用说明:
    echo   启动服务: python service_manager.py start
    echo   停止服务: python service_manager.py stop
    echo   查看状态: python service_manager.py status
    echo   查看日志: python service_manager.py logs
    echo   卸载服务: python service_manager.py uninstall
    echo.
    echo 配置文件: config.ini
    echo 日志目录: logs\
    echo.
) else (
    echo ✗ 服务安装失败！
)

pause
