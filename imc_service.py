#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
IMC自动登录Windows服务
"""

import win32serviceutil
import win32service
import win32event
import servicemanager
import logging
import configparser
import requests
import time
import base64
from pathlib import Path
import sys
import os
from datetime import datetime

from header import *


class IMCAutoLoginService(win32serviceutil.ServiceFramework):
    """IMC自动登录Windows服务类"""
    
    _svc_name_ = "IMCAutoLoginService"
    _svc_display_name_ = "IMC Auto Login Service"
    _svc_description_ = "自动登录IMC网络认证系统的Windows后台服务"
    
    def __init__(self, args):
        win32serviceutil.ServiceFramework.__init__(self, args)
        self.hWaitStop = win32event.CreateEvent(None, 0, 0, None)
        self.running = True
        
        # 获取服务所在目录
        self.service_dir = Path(__file__).parent.absolute()
        
        # 初始化日志系统
        self._setup_logging()
        
        # 初始化配置
        self.username = ''
        self.password = ''
        self.login_interval = 1000  # 默认登录间隔（秒）
        
        self.logger.info("IMC自动登录服务初始化完成")
    
    def _setup_logging(self):
        """设置日志系统"""
        # 创建logs目录
        log_dir = self.service_dir / "logs"
        log_dir.mkdir(exist_ok=True)
        
        # 配置日志
        log_file = log_dir / f"imc_service_{datetime.now().strftime('%Y%m%d')}.log"
        
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler(log_file, encoding='utf-8'),
                logging.StreamHandler()  # 控制台输出（调试用）
            ]
        )
        
        self.logger = logging.getLogger(self._svc_name_)
        
        # 设置日志轮转（保留最近30天的日志）
        self._cleanup_old_logs(log_dir, days=30)
    
    def _cleanup_old_logs(self, log_dir, days=30):
        """清理旧日志文件"""
        try:
            cutoff_time = time.time() - (days * 24 * 60 * 60)
            for log_file in log_dir.glob("imc_service_*.log"):
                if log_file.stat().st_mtime < cutoff_time:
                    log_file.unlink()
                    self.logger.info(f"已删除过期日志文件: {log_file}")
        except Exception as e:
            self.logger.error(f"清理日志文件时出错: {e}")
    
    def _load_config(self):
        """从配置文件加载配置信息"""
        try:
            config_file = self.service_dir / "config.ini"
            if not config_file.exists():
                self.logger.error(f"配置文件不存在: {config_file}")
                return False
            
            cf = configparser.ConfigParser()
            cf.read(config_file, encoding='utf-8')
            
            self.username = cf.get('info', 'username')
            self.password = cf.get('info', 'password')
            
            # 可选配置项
            if cf.has_option('info', 'login_interval'):
                self.login_interval = cf.getint('info', 'login_interval')
            
            self.logger.info(f"配置加载成功 - 用户名: {self.username}, 登录间隔: {self.login_interval}秒")
            return True
            
        except Exception as e:
            self.logger.error(f"加载配置文件失败: {e}")
            return False
    
    def _login(self):
        """执行登录操作"""
        try:
            self.logger.info("开始执行登录操作")
            
            # 创建会话
            s_req = requests.Session()
            s_req.timeout = 30  # 设置超时
            
            # 获取登录页面
            self.logger.debug(f"访问登录页面: {get_url}")
            response = s_req.get(get_url, headers=get_header)
            response.raise_for_status()
            
            # 准备登录数据
            password_bytes = self.password.encode('utf-8')
            encoded_passwd = base64.b64encode(password_bytes)
            
            postData = { 
                'userName': self.username,
                'userPwd': encoded_passwd,
                'serviceTypeHIDE': '',
                'serviceType': '',
                'isSavePwd': 'on',
                'userurl': '',
                'userip': '',
                'basip': '',
                'language': 'Chinese',
                'usermac': 'null',
                'entrance': 'null',
                'custompath': 'templatePage%2F20140225230636305',
                'portalProxyIP': '202.117.80.138',
                'portalProxyPort': '50200',
                'dcPwdNeedEncrypt': '1',
                'assignIpType': '0',
                'appRootUrl': 'http%3A%2F%2F202.117.80.138%3A8080%2Fportal%2F',
                'manualUrl': '',
                'manualUrlEncryptKey': ''
            }
            
            # 执行登录
            self.logger.debug(f"提交登录请求: {post_url}")
            login_response = s_req.post(post_url, data=postData, headers=post_header)
            login_response.raise_for_status()
            
            # 检查登录结果
            response_text = login_response.text.strip()
            if response_text:
                self.logger.info(f"登录响应: {response_text}")
            else:
                self.logger.info("登录请求已发送，未收到明确响应")
            
            self.logger.info("登录操作完成")
            return True
            
        except requests.exceptions.Timeout:
            self.logger.error("登录请求超时")
            return False
        except requests.exceptions.RequestException as e:
            self.logger.error(f"网络请求失败: {e}")
            return False
        except Exception as e:
            self.logger.error(f"登录过程中发生未知错误: {e}")
            return False
    
    def SvcStop(self):
        """停止服务"""
        self.logger.info("收到服务停止信号")
        self.ReportServiceStatus(win32service.SERVICE_STOP_PENDING)
        win32event.SetEvent(self.hWaitStop)
        self.running = False
        self.logger.info("IMC自动登录服务已停止")
    
    def SvcDoRun(self):
        """服务主循环"""
        try:
            self.logger.info("IMC自动登录服务开始运行")
            servicemanager.LogMsg(
                servicemanager.EVENTLOG_INFORMATION_TYPE,
                servicemanager.PYS_SERVICE_STARTED,
                (self._svc_name_, '')
            )
            
            # 加载配置
            if not self._load_config():
                self.logger.error("配置加载失败，服务无法启动")
                return
            
            # 主循环
            while self.running:
                try:
                    # 执行登录
                    success = self._login()
                    if success:
                        self.logger.info("登录操作成功")
                    else:
                        self.logger.warning("登录操作失败，将在下次间隔后重试")
                    
                    # 等待指定时间或停止信号
                    self.logger.info(f"等待 {self.login_interval} 秒后进行下次登录")
                    
                    # 使用WaitForSingleObject来等待，这样可以响应停止信号
                    wait_result = win32event.WaitForSingleObject(self.hWaitStop, self.login_interval * 1000)
                    
                    if wait_result == win32event.WAIT_OBJECT_0:
                        # 收到停止信号
                        break
                    
                except Exception as e:
                    self.logger.error(f"服务运行过程中发生错误: {e}")
                    # 发生错误时等待较短时间后重试
                    win32event.WaitForSingleObject(self.hWaitStop, 60 * 1000)  # 等待1分钟
            
            self.logger.info("服务主循环结束")
            
        except Exception as e:
            self.logger.error(f"服务运行时发生严重错误: {e}")
            servicemanager.LogErrorMsg(f"IMC自动登录服务发生错误: {e}")


def main():
    """主函数 - 用于调试和直接运行"""
    if len(sys.argv) == 1:
        # 直接运行模式（调试用）
        print("以调试模式运行...")
        service = IMCAutoLoginService([])
        service.SvcDoRun()
    else:
        # 服务模式
        win32serviceutil.HandleCommandLine(IMCAutoLoginService)


if __name__ == '__main__':
    main()
