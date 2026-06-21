import os
import yaml


#配置读取模块
#使用单例模式读取配置，确保配置只加载一次，提高效率

class Config:
    _instance = None
    _config = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        if self._config is None:
            config_path = os.path.join(os.path.dirname(__file__), 'config.yaml')
            with open(config_path, 'r',encoding='utf-8') as f:
                self._config = yaml.safe_load(f)

    @property
    def base_url(self):
        #获取基础url
        return self._config['base_url']

    @property
    def log_config(self):
        #获取日志配置
        return self._config['log']

    @property
    def email_config(self):
        #获取邮件配置
        return self._config['email']

#全局配置实例
config = Config()