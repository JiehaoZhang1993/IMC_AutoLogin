# IMC自动登录Windows服务

## 项目简介

本项目是基于 [@zer0yu/IMC_AutoLogin](https://github.com/zer0yu/IMC_AutoLogin) 的增强版本，专门针对IMC网络认证系统开发的Windows后台服务解决方案。

### 解决的核心问题

1. **网络掉线困扰** - 自动重连，无需手动重复登录
2. **后台运行需求** - 开机自启动，隐藏运行，不占用桌面资源
3. **日志记录缺失** - 完整的运行日志，便于问题排查和状态监控
4. **服务管理复杂** - 一键安装、启动、停止，简化管理流程
5. **稳定性问题** - 异常处理、自动恢复，提高系统可靠性

### 项目特色

相比原始版本，本项目提供了企业级的服务解决方案：

| 功能特性 | 原始版本     | 本项目增强版       |
| -------- | ------------ | ------------------ |
| 运行方式 | 前台脚本运行 | 🔄 Windows后台服务 |
| 日志记录 | 无日志功能   | 📝 完整的日志系统  |
| 服务管理 | 手动启动停止 | 🛠️ 一键安装管理  |
| 异常处理 | 基础异常处理 | 🔒 完善的异常恢复  |
| 状态监控 | 无监控功能   | 📊 实时状态查看    |
| 开机启动 | 不支持       | ✅ 自动开机启动    |
| 安装部署 | 手动配置     | 🚀 图形化安装      |
| 维护管理 | 命令行操作   | 🔧 多种管理方式    |

**核心优势：**

- 🔄 **自动化运行** - Windows服务形式，无需人工干预
- 📝 **完善日志** - 详细记录每次登录状态和异常信息
- 🛠️ **便捷管理** - 图形化安装脚本和命令行管理工具
- 🔒 **稳定可靠** - 完整的异常处理和自动恢复机制
- 📊 **状态监控** - 实时查看服务状态和运行日志
- 🔧 **易于维护** - 模块化设计，便于定制和扩展

### 适用场景

本项目特别适合以下用户群体：

- 🏢 **企业用户** - 需要稳定可靠的网络认证服务
- 🏠 **家庭用户** - 希望实现网络自动重连的个人用户
- 💻 **开发人员** - 需要无人值守运行环境的技术人员
- 🔧 **系统管理员** - 负责维护网络连接稳定性的运维人员

这是一个改造后的IMC自动登录系统，支持作为Windows后台服务运行，具备完善的日志记录功能。

## 功能特性

- ✅ Windows后台服务支持
- ✅ 完善的日志记录系统
- ✅ 自动日志轮转和清理
- ✅ 配置文件热加载
- ✅ 异常处理和自动重试
- ✅ 服务状态监控
- ✅ 向后兼容原有脚本

## 项目结构

```
IMC_AutoLogin/
├── config.ini              # 配置文件
├── header.py               # 网络请求头定义
├── imc_autologin.py        # 原有脚本（兼容模式）
├── imc_service.py          # Windows服务主程序
├── service_manager.py      # 服务管理工具
├── requirements.txt        # Python依赖包
├── test_config.py          # 配置测试工具
├── install.bat            # 一键安装脚本
├── install_safe.bat       # 安全安装脚本（推荐）
├── Install-Service.ps1     # PowerShell安装脚本
├── start_service.bat      # 启动服务脚本
├── stop_service.bat       # 停止服务脚本
├── view_logs.bat          # 查看日志脚本
├── logs/                  # 日志目录（自动创建）
└── README.md             # 使用说明
```

## 快速开始

### 1. 环境要求

- Windows 10/11 或 Windows Server 2016+
- Python 3.6 或更高版本
- 管理员权限（安装和管理服务时需要）

### 2. 安装依赖

**方法一：一键安装（推荐）**

1. 右键点击 `install_safe.bat` 或 `install.bat`
2. 选择"以管理员身份运行"
3. 按提示完成安装

**方法二：手动安装**

```powershell
# 切换到项目目录
cd C:\Users\dell\Desktop\IMC_AutoLogin

# 安装Python依赖
pip install -r requirements.txt

# 安装服务
python service_manager.py install
```

**重要提示：**

- 必须以管理员身份运行安装脚本
- 确保在项目根目录中执行命令
- 如果遇到路径问题，请使用 `install_safe.bat` 脚本

### 3. 配置设置

编辑 `config.ini` 文件：

```ini
[info]
username = 你的用户名
password = 你的密码
# 登录间隔时间（秒），默认1000秒
login_interval = 1000

[logging]
# 日志级别: DEBUG, INFO, WARNING, ERROR, CRITICAL
log_level = INFO
# 日志保留天数
log_retention_days = 30

[service]
# 服务显示名称
display_name = IMC Auto Login Service
# 服务描述
description = 自动登录IMC网络认证系统的Windows后台服务
```

## 使用方法

### 方式一：使用批处理脚本（推荐）

- **安装服务**: 双击 `install.bat`（需要管理员权限）
- **启动服务**: 双击 `start_service.bat`
- **停止服务**: 双击 `stop_service.bat`
- **查看日志**: 双击 `view_logs.bat`

### 方式二：使用命令行

#### 服务管理

```powershell
# 安装服务（需要管理员权限）
python service_manager.py install

# 启动服务
python service_manager.py start

# 停止服务
python service_manager.py stop

# 重启服务
python service_manager.py restart

# 查看服务状态
python service_manager.py status

# 查看日志（最近50行）
python service_manager.py logs

# 查看日志（指定行数）
python service_manager.py logs --lines 100

# 调试模式运行（前台运行）
python service_manager.py debug

# 卸载服务
python service_manager.py uninstall
```

#### 独立运行模式（兼容原有功能）

```powershell
# 直接运行脚本（前台运行，按Ctrl+C停止）
python imc_autologin.py
```

## 日志系统

### 日志文件位置

- 服务日志: `logs/imc_service_YYYYMMDD.log`
- 独立运行日志: `logs/imc_autologin_YYYYMMDD.log`

### 日志级别

- **INFO**: 正常操作信息
- **WARNING**: 警告信息（如登录失败）
- **ERROR**: 错误信息
- **DEBUG**: 调试信息（详细的网络请求等）

### 日志轮转

- 每天创建新的日志文件
- 自动清理超过保留期限的日志文件（默认30天）
- 日志文件采用UTF-8编码

## 服务管理

### Windows服务控制台

安装后，也可以通过Windows服务控制台管理：

1. 按 `Win + R`，输入 `services.msc`
2. 找到 "IMC Auto Login Service"
3. 右键进行启动、停止、重启等操作

### 开机自启动

服务安装后默认为手动启动，如需开机自启动：

1. 打开服务控制台 (`services.msc`)
2. 找到 "IMC Auto Login Service"
3. 右键 → 属性 → 启动类型 → 选择"自动"

## 故障排除

### 常见问题

1. **服务安装失败 - 文件找不到**

   ```
   ERROR: Could not open requirements file: [Errno 2] No such file or directory
   ```

   **解决方案：**

   - 确保在项目根目录中运行脚本
   - 使用 `install_safe.bat` 脚本（自动处理路径问题）
   - 或手动切换到项目目录：`cd C:\Users\dell\Desktop\IMC_AutoLogin`
2. **服务安装失败 - 权限问题**

   - 确保以管理员权限运行
   - 检查Python环境是否正确安装
   - 确保已安装pywin32包
3. **Python依赖包安装失败**

   ```
   pip install pywin32
   ```

   如果仍有问题，尝试：

   ```
   python -m pip install --upgrade pip
   pip install pywin32==227
   ```
4. **登录失败**

   - 检查config.ini中的用户名密码是否正确
   - 查看日志文件中的详细错误信息
   - 确认网络连接正常
5. **服务无法启动**

   - 检查配置文件是否存在且格式正确
   - 查看Windows事件查看器中的服务日志
   - 使用调试模式运行: `python service_manager.py debug`

### 调试步骤

1. **使用调试模式**:

   ```powershell
   python service_manager.py debug
   ```
2. **查看详细日志**:

   ```powershell
   python service_manager.py logs --lines 200
   ```
3. **检查配置文件**:
   确保config.ini文件编码为UTF-8，且格式正确

## 安全说明

- 配置文件中的密码以明文存储，请注意文件权限设置
- 建议定期更改密码并更新配置文件
- 日志文件可能包含敏感信息，请妥善保管

## 更新历史

### v2.0.0 (Windows服务增强版)

- ✨ 添加Windows服务支持
- 📝 完善的日志记录系统
- ⚙️ 配置文件增强
- 🔧 异常处理优化
- 🔄 向后兼容性保持
- 🚀 一键安装部署
- 📊 服务状态监控

### v1.0.0 (基于原始项目)

- 🎯 基础自动登录功能
- ⚙️ 配置文件支持
- 🌐 IMC网络认证
- 📦 基于 [@zer0yu/IMC_AutoLogin](https://github.com/zer0yu/IMC_AutoLogin)

## 致谢

本项目基于 [@zer0yu/IMC_AutoLogin](https://github.com/zer0yu/IMC_AutoLogin) 开发，感谢原作者提供的基础框架和核心登录逻辑。

### 原始项目特点

- 简单易用的IMC网络认证脚本
- 基础的自动登录功能
- 配置文件支持

### 本项目增强

- 完整的Windows服务架构
- 企业级日志记录系统
- 专业的服务管理工具
- 完善的异常处理机制
- 用户友好的安装和管理界面

## 许可证

本项目基于原始项目进行增强开发，遵循开源精神，仅供学习和个人使用。

### 免责声明

- 本工具仅用于合法的网络认证自动化需求
- 使用者应遵守相关网络使用政策和法律法规
- 开发者不对使用本工具产生的任何后果承担责任

## 支持

如遇问题，请检查日志文件或使用调试模式运行以获取详细信息。

### 获取帮助

1. 查看 [故障排除](#故障排除) 部分
2. 运行 `python service_manager.py debug` 进行调试
3. 检查 `logs/` 目录中的详细日志
4. 使用 `python test_config.py` 验证配置

### 贡献指南

欢迎提交问题报告和改进建议，让这个项目变得更好！
