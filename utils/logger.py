import logging
import os
from config import config


#日志记录功能

class Logger:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialized = False
        return cls._instance

    def __init__(self):
        if self._initialized:
            return
        self._initialized = True

        #创建logger实例
        self.logger = logging.getLogger('APITest')
        self.logger.setLevel(getattr(logging,config.log_config['level']))

        #避免重复添加handler
        if not self.logger.handlers:
            #日志格式
            formatters = logging.Formatter(config.log_config['format'])

            #控制台处理器
            console_handler = logging.StreamHandler()
            console_handler.setLevel(logging.DEBUG)
            console_handler.setFormatter(formatters)
            self.logger.addHandler(console_handler)

            #文件处理器
            log_dir = os.path.dirname(config.log_config['file'])
            if not os.path.exists(log_dir):
                os.makedirs(log_dir)
            file_handler = logging.FileHandler(
                config.log_config['file'],
                encoding='utf-8'
            )
            file_handler.setLevel(logging.DEBUG)
            file_handler.setFormatter(formatters)
            self.logger.addHandler(file_handler)

    def debug(self,msg):
        self.logger.debug(msg)

    def info(self,msg):
        self.logger.info(msg)

    def warning(self,msg):
        self.logger.warning(msg)

    def error(self,msg):
        self.logger.error(msg)

    def critical(self,msg):
        self.logger.critical(msg)

#全局日志实例
logger = Logger()
