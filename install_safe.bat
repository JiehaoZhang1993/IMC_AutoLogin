@echo off
chcp 65001 >nul

:: 获取脚本所在目录的完整路径
set "SCRIPT_DIR=%~dp0"
:: 移除末尾的反斜杠
if "%SCRIPT_DIR:~-1%"=="\" set "SCRIPT_DIR=%SCRIPT_DIR:~0,-1%"

echo ======================================
echo IMC自动登录服务 - 安全安装脚本
echo ======================================
echo 脚本位置: %SCRIPT_DIR%
echo.

:: 切换到脚本所在目录
cd /d "%SCRIPT_DIR%"
echo 当前工作目录: %CD%
echo.

:: 检查管理员权限
echo 正在检查管理员权限...
net session >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ 错误: 需要管理员权限！
    echo.
    echo 解决方法:
    echo 1. 右键点击此脚本
    echo 2. 选择"以管理员身份运行"
    echo.
    pause
    exit /b 1
)
echo ✅ 管理员权限检查通过
echo.

:: 检查必要文件是否存在
echo 正在检查项目文件...
set "MISSING_FILES="

if not exist "requirements.txt" (
    set "MISSING_FILES=%MISSING_FILES% requirements.txt"
)
if not exist "service_manager.py" (
    set "MISSING_FILES=%MISSING_FILES% service_manager.py"
)
if not exist "imc_service.py" (
    set "MISSING_FILES=%MISSING_FILES% imc_service.py"
)
if not exist "header.py" (
    set "MISSING_FILES=%MISSING_FILES% header.py"
)

if not "%MISSING_FILES%"=="" (
    echo ❌ 错误: 以下必要文件缺失:%MISSING_FILES%
    echo.
    echo 请确保以下文件存在于 %SCRIPT_DIR% 目录中:
    echo   - requirements.txt
    echo   - service_manager.py
    echo   - imc_service.py
    echo   - header.py
    echo   - config.ini
    echo.
    pause
    exit /b 1
)

if not exist "config.ini" (
    echo ⚠️  警告: 未找到 config.ini 文件！
    echo 请确保配置文件存在并包含正确的用户名密码
    echo.
    set /p "CONTINUE=是否继续安装? (y/N): "
    if /i not "!CONTINUE!"=="y" (
        echo 安装已取消
        pause
        exit /b 1
    )
    echo.
)

echo ✅ 项目文件检查完成
echo.

:: 检查Python环境
echo 正在检查Python环境...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ 错误: 未找到Python！
    echo.
    echo 请先安装Python 3.6或更高版本
    echo 下载地址: https://www.python.org/downloads/
    echo.
    pause
    exit /b 1
)

:: 显示Python版本
for /f "tokens=*" %%i in ('python --version 2^>^&1') do set "PYTHON_VERSION=%%i"
echo ✅ Python环境: %PYTHON_VERSION%
echo.

:: 运行配置测试
echo 正在运行配置测试...
if exist "test_config.py" (
    python test_config.py
    if %errorlevel% neq 0 (
        echo ⚠️  配置测试未完全通过，但继续安装...
    )
    echo.
) else (
    echo ⚠️  未找到配置测试脚本，跳过测试
    echo.
)

:: 安装Python依赖
echo 正在安装Python依赖包...
python -m pip install -r requirements.txt
if %errorlevel% eq 0 (
    echo ✅ 依赖包安装成功
) else (
    echo ⚠️  依赖包安装可能有问题，但继续安装服务...
)
echo.

:: 安装Windows服务
echo 正在安装Windows服务...
python service_manager.py install
if %errorlevel% eq 0 (
    echo.
    echo 🎉 服务安装成功！
    echo ================================
    echo.
    echo 📋 使用说明:
    echo   启动服务: python service_manager.py start
    echo   停止服务: python service_manager.py stop  
    echo   查看状态: python service_manager.py status
    echo   查看日志: python service_manager.py logs
    echo   卸载服务: python service_manager.py uninstall
    echo.
    echo 📋 或使用批处理脚本:
    echo   start_service.bat  - 启动服务
    echo   stop_service.bat   - 停止服务
    echo   view_logs.bat      - 查看日志
    echo.
    echo 📁 重要文件:
    echo   配置文件: config.ini
    echo   日志目录: logs\
    echo.
    
    :: 询问是否立即启动服务
    set /p "START_NOW=是否立即启动服务? (y/N): "
    if /i "!START_NOW!"=="y" (
        echo.
        echo 正在启动服务...
        python service_manager.py start
        if %errorlevel% eq 0 (
            echo ✅ 服务启动成功！
            echo.
            echo 💡 提示: 可以使用 view_logs.bat 查看运行日志
        ) else (
            echo ❌ 服务启动失败，请检查配置和日志
        )
    )
    
) else (
    echo ❌ 服务安装失败！
    echo.
    echo 🔧 故障排除建议:
    echo 1. 确保以管理员身份运行
    echo 2. 检查防火墙和杀毒软件设置
    echo 3. 查看错误信息并检查配置文件
    echo 4. 运行 python service_manager.py debug 进行调试
)

echo.
echo ================================
pause
