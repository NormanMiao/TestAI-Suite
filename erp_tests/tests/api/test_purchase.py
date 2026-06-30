"""
采购单接口测试用例
演示用例：基于httpbin.org公共测试接口，展示框架能力
真实项目对接时替换为实际接口和断言即可
"""
import allure
import pytest
from test_framework.common import client, assertions


@allure.feature("采购管理模块")
@allure.story("采购单查询")
class TestPurchaseOrder:
    """采购单接口测试"""

    @allure.title("查询采购单列表成功")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.smoke
    def test_get_purchase_list(self):
        """查询采购单列表成功"""
        with allure.step("发送查询采购单列表请求"):
            response = client.get(
                "/get",
                params={
                    "page": 1,
                    "pagesize": 20,
                    "type": "purchase"
                }
            )

        with allure.step("验证查询结果"):
            assertions.assert_status_code(response, 200)
            assertions.assert_response_time(response, 3000)
            assertions.assert_json_contains(response, ["args", "headers", "url"])
            assertions.assert_json_value(response, "args.page", "1")
            assertions.assert_json_value(response, "args.pagesize", "20")

    @allure.title("根据单号查询采购单详情")
    @allure.severity(allure.severity_level.NORMAL)
    def test_get_purchase_detail(self):
        """根据单号查询采购单详情"""
        with allure.step("查询采购单详情"):
            response = client.get(
                "/get",
                params={
                    "billno": "CG20240001",
                    "type": "detail"
                }
            )

        with allure.step("验证详情结果"):
            assertions.assert_status_code(response, 200)
            assertions.assert_response_time(response, 3000)
            assertions.assert_json_value(response, "args.billno", "CG20240001")
