import yaml
import os
from utils.logger import logger


#yaml数据加载器
class DataLoader:

    #加载YAML文件
    @staticmethod
    def load_yaml(file_path):
        """
        Args:
            file_path: YAML文件路径

        Returns:
            解析后的Python对象（通常是字典或列表）
        """
        #获取数据目录绝对路径
        data_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data')
        full_path = os.path.join(data_dir, file_path)

        logger.debug(f"加载数据文件：{full_path}")

        with open(full_path, 'r', encoding='utf-8') as f:
            data = yaml.safe_load(f)

        return data

    #加载测试用例数据
    def load_test_cases(self, file_path):
        """
        Args:
            file_path: 测试数据文件路径

        Returns:
            测试用例列表，每个用例是一个字典
        """
        data = DataLoader.load_yaml(file_path)
        return data.get("test_cases",[])

#全局数据加载器
data_loader = DataLoader()