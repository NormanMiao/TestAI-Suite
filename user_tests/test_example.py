"""
用户自定义用例示例
按照这个格式写你自己的用例即可，框架会自动发现并执行
"""
import allure
import pytest
from testai.core import assertions


@allure.feature("用户自定义用例")
@allure.story("示例用例")
class TestUserExample:

    @pytest.fixture(autouse=True)
    def setup(self, api_client):
        self.client = api_client
        # 可以在这里修改base_url为你自己的测试环境
        # self.client.base_url = "http://your-test-env.com"

    @allure.title("示例GET请求")
    @pytest.mark.smoke
    @pytest.mark.p0
    def test_example_get(self):
        """这是一个示例用例，你可以删掉写自己的"""
        r = self.client.get("/get", params={"test": "user_case"})
        assertions.assert_status_code(r, 200)
