"""
用户自己的测试用例公共fixture
和examples里的一样，直接用框架提供的client、config、logger即可
"""
import pytest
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
