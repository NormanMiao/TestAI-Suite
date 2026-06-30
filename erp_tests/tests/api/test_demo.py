"""
框架演示用例 - 基于公开HTTP测试服务httpbin.org
用于展示测试框架的能力，运行即可看到通过的用例和Allure报告
"""
import allure
import pytest
from test_framework.common import HttpClient, assertions


@allure.feature("框架演示")
@allure.story("HTTP基础请求测试")
class TestDemo:
    """框架演示用例 - 展示各种断言和请求能力"""

    @pytest.fixture(autouse=True)
    def setup(self, api_client):
        self.client = api_client
        # 演示用例使用httpbin.org作为测试服务
        self.client.base_url = "https://httpbin.org"

    @allure.title("GET请求测试")
    @allure.severity(allure.severity_level.BLOCKER)
    @pytest.mark.smoke
    def test_get_request(self):
        """测试GET请求是否正常"""
        r = self.client.get("/get", params={"name": "testai", "version": "1.0"})
        assertions.assert_status_code(r, 200)
        assertions.assert_json_contains(r, ["args", "headers", "url"])
        assertions.assert_response_time(r, 5000)

    @allure.title("POST表单请求测试")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.smoke
    def test_post_form(self):
        """测试POST表单请求"""
        data = {
            "username": "admin",
            "password": "123456",
            "remember": True
        }
        r = self.client.post("/post", data=data)
        assertions.assert_status_code(r, 200)
        assertions.assert_json_contains(r, ["form", "headers"])
        assert r.json()["form"]["username"] == "admin"

    @allure.title("POST JSON请求测试")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_post_json(self):
        """测试POST JSON请求"""
        json_data = {
            "name": "TestAI Suite",
            "version": "1.0.0",
            "features": ["AI用例生成", "自动化框架", "Allure报告"]
        }
        r = self.client.post("/post", json=json_data)
        assertions.assert_status_code(r, 200)
        assert r.json()["json"]["name"] == "TestAI Suite"
        assert len(r.json()["json"]["features"]) == 3

    @allure.title("请求头测试")
    @allure.severity(allure.severity_level.NORMAL)
    def test_headers(self):
        """测试自定义请求头"""
        headers = {"X-Test-Header": "TestAI-Suite", "X-Version": "1.0"}
        self.client.session.headers.update(headers)
        r = self.client.get("/headers")
        assertions.assert_status_code(r, 200)
        assert r.json()["headers"]["X-Test-Header"] == "TestAI-Suite"

    @allure.title("状态码测试 - 200")
    @allure.severity(allure.severity_level.NORMAL)
    def test_status_200(self):
        """测试200状态码"""
        r = self.client.get("/status/200")
        assertions.assert_status_code(r, 200)

    @allure.title("状态码测试 - 404")
    @allure.severity(allure.severity_level.NORMAL)
    def test_status_404(self):
        """测试404状态码（异常场景）"""
        r = self.client.get("/status/404")
        assertions.assert_status_code(r, 404)

    @allure.title("响应时间测试")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.performance
    def test_response_time(self):
        """测试接口响应时间小于3秒"""
        r = self.client.get("/delay/1")  # 延迟1秒返回
        assertions.assert_response_time(r, 3000)
