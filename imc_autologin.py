#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
IMC自动登录脚本 - 兼容原有功能的独立运行版本
此文件保持原有功能不变，新的服务功能请使用 imc_service.py
"""

import configparser
import requests
import time
import base64
import logging
from pathlib import Path
from datetime import datetime

from header import *

_username = ''
_password = ''


def setup_logging():
    """设置日志系统（独立运行模式）"""
    # 创建logs目录
    log_dir = Path(__file__).parent / "logs"
    log_dir.mkdir(exist_ok=True)
    
    # 配置日志
    log_file = log_dir / f"imc_autologin_{datetime.now().strftime('%Y%m%d')}.log"
    
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler(log_file, encoding='utf-8'),
            logging.StreamHandler()
        ]
    )
    
    return logging.getLogger(__name__)


def login(login_name, login_passwd, logger=None):
    """执行登录操作"""
    try:
        if logger:
            logger.info("开始执行登录操作")
        
        s_req = requests.Session()
        s_req.timeout = 30  # 设置超时
        
        # 获取登录页面
        f = s_req.get(get_url, headers=get_header)
        f.raise_for_status()
        
        # 准备登录数据
        password_bytes = _password.encode('utf-8')
        _passwd = base64.b64encode(password_bytes)

        postData = { 
            'userName': _username,
            'userPwd': _passwd,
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
        response = s_req.post(post_url, data=postData, headers=post_header)
        response.raise_for_status()
        
        if logger:
            response_text = response.text.strip()
            if response_text:
                logger.info(f"登录响应: {response_text}")
            else:
                logger.info("登录请求已发送")
            logger.info("登录操作完成")
        
        return True
        
    except requests.exceptions.Timeout:
        if logger:
            logger.error("登录请求超时")
        else:
            print("错误: 登录请求超时")
        return False
    except requests.exceptions.RequestException as e:
        if logger:
            logger.error(f"网络请求失败: {e}")
        else:
            print(f"错误: 网络请求失败 - {e}")
        return False
    except Exception as e:
        if logger:
            logger.error(f"登录过程中发生未知错误: {e}")
        else:
            print(f"错误: 登录过程中发生未知错误 - {e}")
        return False


def get_item_from_ini():
    """从.ini文件中载入账户密码信息"""
    global _username
    global _password
    
    try:
        config_file = Path(__file__).parent / 'config.ini'
        cf = configparser.ConfigParser()
        cf.read(config_file, encoding='utf-8')
        
        _username = cf.get('info', 'username')
        _password = cf.get('info', 'password')
        
        return True
        
    except Exception as e:
        print(f"错误: 无法读取配置文件 - {e}")
        return False


def main():
    """主函数"""
    print("IMC自动登录脚本启动")
    print("提示: 如需Windows后台服务，请使用 service_manager.py")
    print("-" * 50)
    
    # 设置日志
    logger = setup_logging()
    logger.info("IMC自动登录脚本启动")
    
    # 加载配置
    if not get_item_from_ini():
        logger.error("配置加载失败，程序退出")
        return
    
    logger.info(f"配置加载成功 - 用户名: {_username}")
    
    try:
        while True:
            success = login(_username, _password, logger)
            if success:
                logger.info("登录操作成功")
            else:
                logger.warning("登录操作失败，将在下次间隔后重试")
            
            logger.info("等待1000秒后进行下次登录")
            time.sleep(1000)
            
    except KeyboardInterrupt:
        logger.info("收到中断信号，程序退出")
        print("\n程序已停止")
    except Exception as e:
        logger.error(f"程序运行时发生错误: {e}")
        print(f"错误: {e}")


if __name__ == '__main__':
    main()