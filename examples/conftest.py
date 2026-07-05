"""
示例用例公共fixture
"""
import pytest
import allure
from testai.core import client, config, logger


@pytest.fixture(autouse=True)
def auto_log():
    """自动记录用例开始结束日志"""
    logger.info("=" * 60)
    logger.info("开始执行测试用例")
    yield
    logger.info("测试用例执行结束")
    logger.info("=" * 60)


@pytest.fixture
def api_client():
    """返回HTTP客户端实例"""
    return client
