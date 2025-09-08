# IMC自动登录服务 - PowerShell安装脚本
# 需要以管理员身份运行PowerShell

param(
    [switch]$Force,
    [switch]$Help
)

# 显示帮助信息
if ($Help) {
    Write-Host "IMC自动登录服务 - PowerShell安装脚本" -ForegroundColor Green
    Write-Host ""
    Write-Host "用法:"
    Write-Host "  .\Install-Service.ps1          # 标准安装"
    Write-Host "  .\Install-Service.ps1 -Force   # 强制重新安装"
    Write-Host "  .\Install-Service.ps1 -Help    # 显示此帮助"
    Write-Host ""
    exit 0
}

Write-Host "======================================" -ForegroundColor Green
Write-Host "IMC自动登录服务 - PowerShell安装脚本" -ForegroundColor Green
Write-Host "======================================" -ForegroundColor Green

# 检查管理员权限
if (-NOT ([Security.Principal.WindowsPrincipal] [Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole([Security.Principal.WindowsBuiltInRole] "Administrator")) {
    Write-Host "错误: 需要管理员权限！" -ForegroundColor Red
    Write-Host "请右键点击PowerShell，选择'以管理员身份运行'，然后重新执行此脚本" -ForegroundColor Yellow
    Read-Host "按Enter键退出"
    exit 1
}

# 检查Python环境
Write-Host "正在检查Python环境..." -ForegroundColor Yellow
try {
    $pythonVersion = python --version 2>&1
    if ($LASTEXITCODE -eq 0) {
        Write-Host "✓ Python环境: $pythonVersion" -ForegroundColor Green
    } else {
        throw "Python未找到"
    }
} catch {
    Write-Host "✗ 错误: 未找到Python！请先安装Python 3.6或更高版本" -ForegroundColor Red
    Write-Host "下载地址: https://www.python.org/downloads/" -ForegroundColor Yellow
    Read-Host "按Enter键退出"
    exit 1
}

# 检查配置文件
Write-Host "正在检查配置文件..." -ForegroundColor Yellow
if (Test-Path "config.ini") {
    Write-Host "✓ 找到配置文件: config.ini" -ForegroundColor Green
} else {
    Write-Host "✗ 警告: 未找到config.ini配置文件" -ForegroundColor Yellow
    Write-Host "请确保配置文件存在并包含正确的用户名密码" -ForegroundColor Yellow
}

# 运行配置测试
Write-Host "正在运行配置测试..." -ForegroundColor Yellow
try {
    python test_config.py
    if ($LASTEXITCODE -ne 0) {
        Write-Host "警告: 配置测试未完全通过，但继续安装..." -ForegroundColor Yellow
    }
} catch {
    Write-Host "警告: 无法运行配置测试" -ForegroundColor Yellow
}

# 安装Python依赖
Write-Host "正在安装Python依赖包..." -ForegroundColor Yellow
try {
    python -m pip install -r requirements.txt
    if ($LASTEXITCODE -eq 0) {
        Write-Host "✓ 依赖包安装完成" -ForegroundColor Green
    } else {
        Write-Host "警告: 依赖包安装可能有问题，但继续安装服务..." -ForegroundColor Yellow
    }
} catch {
    Write-Host "警告: 依赖包安装失败" -ForegroundColor Yellow
}

# 如果强制安装，先卸载现有服务
if ($Force) {
    Write-Host "正在卸载现有服务..." -ForegroundColor Yellow
    try {
        python service_manager.py uninstall 2>$null
        Start-Sleep -Seconds 2
    } catch {
        # 忽略卸载错误
    }
}

# 安装Windows服务
Write-Host "正在安装Windows服务..." -ForegroundColor Yellow
try {
    python service_manager.py install
    if ($LASTEXITCODE -eq 0) {
        Write-Host "✓ 服务安装成功！" -ForegroundColor Green
        
        Write-Host ""
        Write-Host "安装完成！" -ForegroundColor Green -BackgroundColor DarkGreen
        Write-Host ""
        Write-Host "使用说明:" -ForegroundColor Cyan
        Write-Host "  启动服务: python service_manager.py start" -ForegroundColor White
        Write-Host "  停止服务: python service_manager.py stop" -ForegroundColor White
        Write-Host "  查看状态: python service_manager.py status" -ForegroundColor White
        Write-Host "  查看日志: python service_manager.py logs" -ForegroundColor White
        Write-Host "  卸载服务: python service_manager.py uninstall" -ForegroundColor White
        Write-Host ""
        Write-Host "或者使用批处理脚本:" -ForegroundColor Cyan
        Write-Host "  start_service.bat  - 启动服务" -ForegroundColor White
        Write-Host "  stop_service.bat   - 停止服务" -ForegroundColor White
        Write-Host "  view_logs.bat      - 查看日志" -ForegroundColor White
        Write-Host ""
        Write-Host "配置文件: config.ini" -ForegroundColor Cyan
        Write-Host "日志目录: logs\" -ForegroundColor Cyan
        Write-Host ""
        
        # 询问是否立即启动服务
        $start = Read-Host "是否立即启动服务? (y/N)"
        if ($start -eq "y" -or $start -eq "Y") {
            Write-Host "正在启动服务..." -ForegroundColor Yellow
            python service_manager.py start
            if ($LASTEXITCODE -eq 0) {
                Write-Host "✓ 服务启动成功！" -ForegroundColor Green
            } else {
                Write-Host "✗ 服务启动失败，请检查配置和日志" -ForegroundColor Red
            }
        }
        
    } else {
        Write-Host "✗ 服务安装失败！" -ForegroundColor Red
        Write-Host "请检查错误信息并重试" -ForegroundColor Yellow
    }
} catch {
    Write-Host "✗ 安装过程中发生错误: $_" -ForegroundColor Red
}

Write-Host ""
Read-Host "按Enter键退出"
