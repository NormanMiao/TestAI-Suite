"""
配置管理模块
"""
import os
import yaml
from typing import Any, Dict


class Config:
    """配置单例类"""
    _instance = None
    _config: Dict[str, Any] = None
    _root_dir: str = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            # 项目根目录：testai目录的上一级
            cls._root_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
            cls._instance._load_config()
        return cls._instance

    def _load_config(self):
        """加载配置文件"""
        config_path = os.path.join(self._root_dir, "config.yaml")
        with open(config_path, "r", encoding="utf-8") as f:
            self._config = yaml.safe_load(f)

    @property
    def root_dir(self) -> str:
        """项目根目录"""
        return self._root_dir

    @property
    def test_dir(self) -> str:
        """测试用例目录"""
        test_dir = self._config.get("test_dir", "./user_tests")
        # 转成绝对路径
        if not os.path.isabs(test_dir):
            test_dir = os.path.join(self._root_dir, test_dir)
        os.makedirs(test_dir, exist_ok=True)
        return test_dir

    @property
    def env(self) -> str:
        """当前环境"""
        return self._config.get("env", "test")

    @property
    def base_url(self) -> str:
        """当前环境的base_url"""
        return self._config["environments"][self.env]["base_url"]

    @property
    def timeout(self) -> int:
        """超时时间"""
        return self._config["environments"][self.env].get("timeout", 10)

    @property
    def account(self) -> Dict[str, str]:
        """账号信息"""
        return self._config["environments"][self.env].get("account", {})

    @property
    def allure_results_dir(self) -> str:
        """Allure结果目录"""
        dir_path = self._config.get("allure", {}).get("results_dir", "./reports/allure-results")
        if not os.path.isabs(dir_path):
            dir_path = os.path.join(self._root_dir, dir_path)
        os.makedirs(dir_path, exist_ok=True)
        return dir_path

    @property
    def allure_report_dir(self) -> str:
        """Allure HTML报告目录"""
        dir_path = self._config.get("allure", {}).get("report_dir", "./reports/allure-report")
        if not os.path.isabs(dir_path):
            dir_path = os.path.join(self._root_dir, dir_path)
        os.makedirs(dir_path, exist_ok=True)
        return dir_path

    @property
    def log_dir(self) -> str:
        """日志目录"""
        dir_path = self._config.get("log", {}).get("dir", "./logs")
        if not os.path.isabs(dir_path):
            dir_path = os.path.join(self._root_dir, dir_path)
        os.makedirs(dir_path, exist_ok=True)
        return dir_path

    def get(self, key: str, default: Any = None) -> Any:
        """获取配置项"""
        return self._config.get(key, default)


# 全局配置实例
config = Config()
