@echo off
chcp 65001 >nul

:: 切换到脚本所在目录
cd /d "%~dp0"

echo ======================================
echo IMC自动登录服务 - 快速测试
echo ======================================
echo 当前目录: %CD%
echo.

echo 检查项目文件...
set "ALL_OK=1"

if exist "requirements.txt" (
    echo ✅ requirements.txt
) else (
    echo ❌ requirements.txt 缺失
    set "ALL_OK=0"
)

if exist "service_manager.py" (
    echo ✅ service_manager.py
) else (
    echo ❌ service_manager.py 缺失
    set "ALL_OK=0"
)

if exist "imc_service.py" (
    echo ✅ imc_service.py
) else (
    echo ❌ imc_service.py 缺失
    set "ALL_OK=0"
)

if exist "config.ini" (
    echo ✅ config.ini
) else (
    echo ⚠️  config.ini 缺失
)

if exist "header.py" (
    echo ✅ header.py
) else (
    echo ❌ header.py 缺失
    set "ALL_OK=0"
)

echo.

if "%ALL_OK%"=="1" (
    echo 🎉 所有必要文件都存在！
    echo.
    echo 运行配置测试...
    python test_config.py
    echo.
    echo 💡 现在可以安全地运行 install_safe.bat 进行安装
) else (
    echo ❌ 部分文件缺失，请检查项目完整性
)

echo.
pause
