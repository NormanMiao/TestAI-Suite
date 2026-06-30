"""
ERP测试项目公共fixture
"""
import pytest
import allure
from test_framework.common import client, config, logger


@pytest.fixture(scope="session")
def login_token():
    """
    登录获取token，整个测试会话只执行一次
    """
    with allure.step("登录系统获取token"):
        logger.info("开始登录系统...")
        account = config.account

        # TODO: 等ERP接口确认后替换为真实登录接口
        # 这里先写示例结构，真实接口替换url和参数即可
        try:
            response = client.post(
                "/Json/checkinfo.ashx",
                data={
                    "btntype": "login",
                    "username": account["username"],
                    "password": account["password"]
                }
            )
            # 假设返回 {"code": 0, "token": "xxx"}
            # resp_json = response.json()
            # token = resp_json.get("token")
            # client.set_token(token)
            # logger.info(f"登录成功，token: {token[:20]}...")
            # return token

            # 暂时先返回模拟token，等真实接口通了打开上面的注释
            logger.info("使用模拟token（待真实接口对接后替换）")
            return "mock_token_xxx"
        except Exception as e:
            logger.warning(f"登录失败，使用模拟token: {e}")
            return "mock_token_xxx"


@pytest.fixture(autouse=True)
def auto_log(login_token):
    """
    自动用例日志记录
    """
    logger.info("=" * 60)
    logger.info("开始执行测试用例")
    yield
    logger.info("测试用例执行结束")
    logger.info("=" * 60)


@pytest.fixture
def api_client():
    """
    返回HTTP客户端实例，每个用例独立
    """
    return client
