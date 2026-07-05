"""
登录接口测试用例
演示用例：基于httpbin.org公共测试接口，展示框架能力
真实项目对接时替换为实际接口和断言即可
"""
import allure
import pytest
from testai.core import client, assertions


@allure.feature("用户认证模块")
@allure.story("用户登录")
class TestLogin:
    """登录接口测试"""

    @allure.title("正常登录成功")
    @allure.severity(allure.severity_level.BLOCKER)
    @pytest.mark.smoke
    @pytest.mark.p0
    def test_login_success(self):
        """正确的用户名密码登录成功"""
        with allure.step("发送登录请求"):
            response = client.post(
                "/post",
                data={
                    "username": "admin",
                    "password": "123456"
                }
            )

        with allure.step("验证登录结果"):
            assertions.assert_status_code(response, 200)
            assertions.assert_json_contains(response, ["form", "headers", "url"])
            assertions.assert_json_value(response, "form.username", "admin")
            assertions.assert_response_time(response, 10000)

    @allure.title("用户名错误登录失败")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.p1
    def test_login_wrong_username(self):
        """用户名错误时登录失败（演示用例）"""
        with allure.step("发送登录请求（错误用户名）"):
            response = client.post(
                "/post",
                data={
                    "username": "wrong_user",
                    "password": "123456"
                }
            )

        with allure.step("验证请求成功发送"):
            assertions.assert_status_code(response, 200)
            assertions.assert_json_value(response, "form.username", "wrong_user")

    @allure.title("密码错误登录失败")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.p1
    def test_login_wrong_password(self):
        """密码错误时登录失败（演示用例）"""
        with allure.step("发送登录请求（错误密码）"):
            response = client.post(
                "/post",
                data={
                    "username": "admin",
                    "password": "wrong_pass"
                }
            )

        with allure.step("验证请求成功发送"):
            assertions.assert_status_code(response, 200)
            assertions.assert_json_value(response, "form.password", "wrong_pass")

    @allure.title("用户名为空登录失败")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.p2
    def test_login_empty_username(self):
        """用户名为空时参数校验（演示用例）"""
        with allure.step("发送登录请求（用户名为空）"):
            response = client.post(
                "/post",
                data={
                    "username": "",
                    "password": "123456"
                }
            )

        with allure.step("验证参数传递"):
            assertions.assert_status_code(response, 200)
            assertions.assert_json_value(response, "form.username", "")
