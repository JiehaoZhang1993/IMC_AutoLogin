#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
配置文件测试脚本
用于验证配置文件读取和路径处理功能
"""

import configparser
from pathlib import Path
import sys


def test_config_file():
    """测试配置文件读取"""
    print("测试配置文件读取功能...")
    print("=" * 50)
    
    try:
        # 使用pathlib处理路径
        config_file = Path(__file__).parent / 'config.ini'
        print(f"配置文件路径: {config_file}")
        
        if not config_file.exists():
            print("❌ 配置文件不存在")
            return False
        
        # 读取配置
        cf = configparser.ConfigParser()
        cf.read(config_file, encoding='utf-8')
        
        # 检查必需的配置项
        required_sections = ['info', 'logging', 'service']
        for section in required_sections:
            if not cf.has_section(section):
                print(f"❌ 缺少配置节: {section}")
                return False
            else:
                print(f"✅ 找到配置节: {section}")
        
        # 检查关键配置项
        username = cf.get('info', 'username')
        password = cf.get('info', 'password')
        login_interval = cf.getint('info', 'login_interval')
        
        print(f"✅ 用户名: {username}")
        print(f"✅ 密码: {'*' * len(password)}")
        print(f"✅ 登录间隔: {login_interval} 秒")
        
        # 测试日志配置
        log_level = cf.get('logging', 'log_level')
        log_retention = cf.getint('logging', 'log_retention_days')
        
        print(f"✅ 日志级别: {log_level}")
        print(f"✅ 日志保留天数: {log_retention}")
        
        # 测试服务配置
        display_name = cf.get('service', 'display_name')
        description = cf.get('service', 'description')
        
        print(f"✅ 服务显示名: {display_name}")
        print(f"✅ 服务描述: {description}")
        
        print("\n✅ 配置文件测试通过")
        return True
        
    except Exception as e:
        print(f"❌ 配置文件测试失败: {e}")
        return False


def test_log_directory():
    """测试日志目录创建"""
    print("\n测试日志目录创建...")
    print("=" * 50)
    
    try:
        # 创建日志目录
        log_dir = Path(__file__).parent / "logs"
        log_dir.mkdir(exist_ok=True)
        
        if log_dir.exists() and log_dir.is_dir():
            print(f"✅ 日志目录创建成功: {log_dir}")
            return True
        else:
            print("❌ 日志目录创建失败")
            return False
            
    except Exception as e:
        print(f"❌ 日志目录测试失败: {e}")
        return False


def test_imports():
    """测试依赖包导入"""
    print("\n测试Python依赖包...")
    print("=" * 50)
    
    required_packages = [
        ('requests', 'HTTP请求库'),
        ('configparser', '配置文件解析'),
        ('pathlib', '路径处理'),
        ('logging', '日志系统'),
        ('base64', 'Base64编码'),
        ('time', '时间处理'),
    ]
    
    all_ok = True
    
    for package, description in required_packages:
        try:
            __import__(package)
            print(f"✅ {package} - {description}")
        except ImportError:
            print(f"❌ {package} - {description} (未安装)")
            all_ok = False
    
    # 测试Windows服务相关包（仅在Windows上）
    if sys.platform.startswith('win'):
        windows_packages = [
            ('win32serviceutil', 'Windows服务工具'),
            ('win32service', 'Windows服务API'),
            ('win32event', 'Windows事件API'),
            ('servicemanager', 'Windows服务管理器'),
        ]
        
        for package, description in windows_packages:
            try:
                __import__(package)
                print(f"✅ {package} - {description}")
            except ImportError:
                print(f"❌ {package} - {description} (未安装，请运行: pip install pywin32)")
                all_ok = False
    else:
        print("ℹ️  非Windows系统，跳过Windows服务包检查")
    
    return all_ok


def main():
    """主函数"""
    print("IMC自动登录服务 - 配置测试工具")
    print("=" * 60)
    
    success = True
    
    # 测试配置文件
    if not test_config_file():
        success = False
    
    # 测试日志目录
    if not test_log_directory():
        success = False
    
    # 测试依赖包
    if not test_imports():
        success = False
    
    print("\n" + "=" * 60)
    if success:
        print("🎉 所有测试通过！服务可以正常运行")
        print("\n下一步:")
        print("1. 检查config.ini中的用户名密码是否正确")
        print("2. 以管理员身份运行: python service_manager.py install")
        print("3. 启动服务: python service_manager.py start")
    else:
        print("❌ 部分测试失败，请根据上述提示修复问题")
    
    print("=" * 60)


if __name__ == "__main__":
    main()
