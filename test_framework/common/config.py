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

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._load_config()
        return cls._instance

    def _load_config(self):
        """加载配置文件"""
        config_path = os.path.join(
            os.path.dirname(os.path.dirname(__file__)),
            "config",
            "config.yaml"
        )
        with open(config_path, "r", encoding="utf-8") as f:
            self._config = yaml.safe_load(f)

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
        return self._config["environments"][self.env]["timeout"]

    @property
    def account(self) -> Dict[str, str]:
        """账号信息"""
        return self._config["environments"][self.env]["account"]

    @property
    def allure_results_dir(self) -> str:
        """Allure结果目录"""
        dir_path = self._config["allure"]["results_dir"]
        os.makedirs(dir_path, exist_ok=True)
        return dir_path

    def get(self, key: str, default: Any = None) -> Any:
        """获取配置项"""
        return self._config.get(key, default)


# 全局配置实例
config = Config()
