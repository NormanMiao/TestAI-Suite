"""
统一断言封装
"""
import allure
from requests import Response
from .logger import logger


class Assertions:
    """断言类"""

    @staticmethod
    def assert_status_code(response: Response, expected_code: int = 200):
        """断言响应状态码"""
        with allure.step(f"断言状态码为 {expected_code}"):
            actual_code = response.status_code
            logger.info(f"断言状态码: 预期={expected_code}, 实际={actual_code}")
            assert actual_code == expected_code, \
                f"状态码错误: 预期 {expected_code}, 实际 {actual_code}, 响应内容: {response.text[:500]}"

    @staticmethod
    def assert_success(response: Response, success_code: int = 200):
        """断言接口请求成功（状态码200且业务码成功）"""
        Assertions.assert_status_code(response, success_code)
        with allure.step("断言接口业务成功"):
            try:
                resp_json = response.json()
                # 兼容不同系统的业务码字段
                code = resp_json.get("code", resp_json.get("status", resp_json.get("errcode", 0)))
                if code != 0 and code != 200 and code != "0" and code != "200":
                    msg = resp_json.get("msg", resp_json.get("message", "未知错误"))
                    logger.error(f"接口业务失败: code={code}, msg={msg}")
                    assert False, f"接口业务失败: code={code}, msg={msg}"
                logger.info("接口业务成功")
            except ValueError:
                # 不是JSON格式，只要状态码200就算成功
                logger.info("响应非JSON格式，状态码200视为成功")

    @staticmethod
    def assert_json_contains(response: Response, expected_keys: list):
        """断言响应JSON包含指定字段"""
        with allure.step(f"断言响应包含字段: {expected_keys}"):
            resp_json = response.json()
            for key in expected_keys:
                assert key in resp_json, f"响应中缺少字段: {key}, 实际响应: {resp_json}"
            logger.info(f"响应包含所有预期字段: {expected_keys}")

    @staticmethod
    def assert_json_value(response: Response, key_path: str, expected_value):
        """
        断言JSON中指定路径的值等于预期值
        key_path支持点号分隔，比如 "data.token"、"data.user.name"
        """
        with allure.step(f"断言 {key_path} = {expected_value}"):
            resp_json = response.json()
            keys = key_path.split(".")
            value = resp_json
            for key in keys:
                assert key in value, f"路径 {key_path} 不存在，在 {key} 处中断，实际响应: {resp_json}"
                value = value[key]

            assert value == expected_value, \
                f"字段 {key_path} 值错误: 预期 {expected_value}, 实际 {value}"
            logger.info(f"字段 {key_path} 值正确: {value}")

    @staticmethod
    def assert_json_not_empty(response: Response, key_path: str):
        """断言JSON中指定路径的值不为空"""
        with allure.step(f"断言 {key_path} 不为空"):
            resp_json = response.json()
            keys = key_path.split(".")
            value = resp_json
            for key in keys:
                assert key in value, f"路径 {key_path} 不存在"
                value = value[key]

            assert value is not None and value != "", f"字段 {key_path} 为空"
            logger.info(f"字段 {key_path} 不为空: {value}")

    @staticmethod
    def assert_response_time(response: Response, max_time: int = 3000):
        """断言响应时间小于指定毫秒数"""
        with allure.step(f"断言响应时间 < {max_time}ms"):
            response_time = response.elapsed.total_seconds() * 1000
            logger.info(f"响应时间: {response_time:.2f}ms")
            assert response_time < max_time, \
                f"响应时间过长: {response_time:.2f}ms > {max_time}ms"


# 全局断言实例
assertions = Assertions()
