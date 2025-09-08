#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
IMC自动登录服务管理工具
用于安装、启动、停止、卸载Windows服务
"""

import subprocess
import sys
import os
from pathlib import Path
import argparse
import time


class ServiceManager:
    """服务管理器"""
    
    def __init__(self):
        self.service_name = "IMCAutoLoginService"
        self.service_script = Path(__file__).parent / "imc_service.py"
        
    def check_admin_privileges(self):
        """检查是否有管理员权限"""
        try:
            import ctypes
            return ctypes.windll.shell32.IsUserAnAdmin()
        except:
            return False
    
    def require_admin(self):
        """要求管理员权限"""
        if not self.check_admin_privileges():
            print("错误: 此操作需要管理员权限")
            print("请以管理员身份运行命令提示符或PowerShell，然后重新执行此命令")
            sys.exit(1)
    
    def install_service(self):
        """安装服务"""
        self.require_admin()
        
        print("正在安装IMC自动登录服务...")
        
        try:
            # 安装服务
            cmd = [sys.executable, str(self.service_script), "install"]
            result = subprocess.run(cmd, capture_output=True, text=True)
            
            if result.returncode == 0:
                print("✓ 服务安装成功")
                print(f"服务名称: {self.service_name}")
                print("服务已安装，但未启动。使用 'python service_manager.py start' 启动服务")
            else:
                print(f"✗ 服务安装失败: {result.stderr}")
                return False
                
        except Exception as e:
            print(f"✗ 安装服务时发生错误: {e}")
            return False
        
        return True
    
    def uninstall_service(self):
        """卸载服务"""
        self.require_admin()
        
        print("正在卸载IMC自动登录服务...")
        
        try:
            # 先停止服务
            self.stop_service(silent=True)
            
            # 卸载服务
            cmd = [sys.executable, str(self.service_script), "remove"]
            result = subprocess.run(cmd, capture_output=True, text=True)
            
            if result.returncode == 0:
                print("✓ 服务卸载成功")
            else:
                print(f"✗ 服务卸载失败: {result.stderr}")
                return False
                
        except Exception as e:
            print(f"✗ 卸载服务时发生错误: {e}")
            return False
        
        return True
    
    def start_service(self):
        """启动服务"""
        self.require_admin()
        
        print("正在启动IMC自动登录服务...")
        
        try:
            cmd = [sys.executable, str(self.service_script), "start"]
            result = subprocess.run(cmd, capture_output=True, text=True)
            
            if result.returncode == 0:
                print("✓ 服务启动成功")
                # 等待一下确保服务正常启动
                time.sleep(2)
                self.check_service_status()
            else:
                print(f"✗ 服务启动失败: {result.stderr}")
                return False
                
        except Exception as e:
            print(f"✗ 启动服务时发生错误: {e}")
            return False
        
        return True
    
    def stop_service(self, silent=False):
        """停止服务"""
        self.require_admin()
        
        if not silent:
            print("正在停止IMC自动登录服务...")
        
        try:
            cmd = [sys.executable, str(self.service_script), "stop"]
            result = subprocess.run(cmd, capture_output=True, text=True)
            
            if result.returncode == 0:
                if not silent:
                    print("✓ 服务停止成功")
            else:
                if not silent:
                    print(f"✗ 服务停止失败: {result.stderr}")
                return False
                
        except Exception as e:
            if not silent:
                print(f"✗ 停止服务时发生错误: {e}")
            return False
        
        return True
    
    def restart_service(self):
        """重启服务"""
        print("正在重启IMC自动登录服务...")
        
        if self.stop_service(silent=True):
            time.sleep(2)  # 等待服务完全停止
            return self.start_service()
        
        return False
    
    def check_service_status(self):
        """检查服务状态"""
        try:
            # 使用sc命令查询服务状态
            cmd = ["sc", "query", self.service_name]
            result = subprocess.run(cmd, capture_output=True, text=True)
            
            if result.returncode == 0:
                output = result.stdout
                if "RUNNING" in output:
                    print("✓ 服务状态: 正在运行")
                elif "STOPPED" in output:
                    print("○ 服务状态: 已停止")
                elif "START_PENDING" in output:
                    print("⧖ 服务状态: 正在启动")
                elif "STOP_PENDING" in output:
                    print("⧖ 服务状态: 正在停止")
                else:
                    print(f"? 服务状态: {output}")
            else:
                print("✗ 服务未安装或查询失败")
                
        except Exception as e:
            print(f"✗ 检查服务状态时发生错误: {e}")
    
    def show_logs(self, lines=50):
        """显示最新的日志"""
        try:
            log_dir = Path(__file__).parent / "logs"
            if not log_dir.exists():
                print("日志目录不存在")
                return
            
            # 找到最新的日志文件
            log_files = list(log_dir.glob("imc_service_*.log"))
            if not log_files:
                print("未找到日志文件")
                return
            
            latest_log = max(log_files, key=lambda f: f.stat().st_mtime)
            print(f"显示最新日志文件: {latest_log}")
            print("-" * 80)
            
            # 显示最后N行
            with open(latest_log, 'r', encoding='utf-8') as f:
                log_lines = f.readlines()
                for line in log_lines[-lines:]:
                    print(line.rstrip())
                    
        except Exception as e:
            print(f"读取日志时发生错误: {e}")
    
    def debug_run(self):
        """调试模式运行（前台运行）"""
        print("以调试模式运行服务（按Ctrl+C停止）...")
        print("-" * 50)
        
        try:
            cmd = [sys.executable, str(self.service_script)]
            subprocess.run(cmd)
        except KeyboardInterrupt:
            print("\n调试运行已停止")
        except Exception as e:
            print(f"调试运行时发生错误: {e}")


def main():
    """主函数"""
    parser = argparse.ArgumentParser(description="IMC自动登录服务管理工具")
    parser.add_argument("action", choices=[
        "install", "uninstall", "start", "stop", "restart", "status", "logs", "debug"
    ], help="要执行的操作")
    parser.add_argument("--lines", type=int, default=50, help="显示日志的行数（默认50行）")
    
    if len(sys.argv) == 1:
        parser.print_help()
        return
    
    args = parser.parse_args()
    manager = ServiceManager()
    
    print(f"IMC自动登录服务管理工具")
    print(f"=" * 50)
    
    if args.action == "install":
        manager.install_service()
    elif args.action == "uninstall":
        manager.uninstall_service()
    elif args.action == "start":
        manager.start_service()
    elif args.action == "stop":
        manager.stop_service()
    elif args.action == "restart":
        manager.restart_service()
    elif args.action == "status":
        manager.check_service_status()
    elif args.action == "logs":
        manager.show_logs(args.lines)
    elif args.action == "debug":
        manager.debug_run()


if __name__ == "__main__":
    main()
