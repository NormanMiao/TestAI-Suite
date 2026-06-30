"""
统一HTTP客户端封装
基于requests，自动处理日志、Allure记录、异常、鉴权
"""
import json
import allure
from typing import Dict, Any, Optional
import requests
from requests import Response

from .config import config
from .logger import logger


class HttpClient:
    """HTTP客户端"""

    def __init__(self, base_url: str = None):
        self.base_url = base_url or config.base_url
        self.timeout = config.timeout
        self.session = requests.Session()
        self.token: Optional[str] = None

        # 默认请求头
        self.session.headers.update({
            "User-Agent": "TestAI-Suite-TestClient/1.0",
            "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8"
        })

    def set_token(self, token: str):
        """设置token"""
        self.token = token
        self.session.headers.update({"Authorization": f"Bearer {token}"})

    def _request(self, method: str, url: str, **kwargs) -> Response:
        """统一请求方法"""
        full_url = self.base_url + url if url.startswith("/") else url

        # 超时处理
        kwargs.setdefault("timeout", self.timeout)

        # 记录请求日志
        logger.info(f"请求: {method.upper()} {full_url}")
        logger.debug(f"请求头: {dict(self.session.headers)}")
        if kwargs.get("params"):
            logger.debug(f"查询参数: {kwargs['params']}")
        if kwargs.get("data"):
            logger.debug(f"表单数据: {kwargs['data']}")
        if kwargs.get("json"):
            logger.debug(f"JSON数据: {json.dumps(kwargs['json'], ensure_ascii=False, indent=2)}")

        # Allure记录请求
        with allure.step(f"{method.upper()} {url}"):
            allure.attach(
                body=f"URL: {full_url}\nMethod: {method.upper()}\nHeaders: {dict(self.session.headers)}\n"
                     f"Params: {kwargs.get('params')}\nData: {kwargs.get('data')}\nJSON: {kwargs.get('json')}",
                name="请求信息",
                attachment_type=allure.attachment_type.TEXT
            )

            try:
                response = self.session.request(method, full_url, **kwargs)
            except requests.exceptions.Timeout:
                logger.error(f"请求超时: {full_url}")
                allure.attach(body="请求超时", name="响应信息", attachment_type=allure.attachment_type.TEXT)
                raise AssertionError(f"请求超时: {method.upper()} {full_url}")
            except requests.exceptions.ConnectionError:
                logger.error(f"连接失败: {full_url}")
                allure.attach(body="连接失败，请检查服务是否启动", name="响应信息", attachment_type=allure.attachment_type.TEXT)
                raise AssertionError(f"连接失败: {method.upper()} {full_url}")

            # 记录响应日志
            logger.info(f"响应: {response.status_code}")
            try:
                response_json = response.json()
                logger.debug(f"响应内容: {json.dumps(response_json, ensure_ascii=False, indent=2)}")
                allure.attach(
                    body=json.dumps(response_json, ensure_ascii=False, indent=2),
                    name="响应内容",
                    attachment_type=allure.attachment_type.JSON
                )
            except:
                logger.debug(f"响应文本: {response.text}")
                allure.attach(
                    body=response.text,
                    name="响应内容",
                    attachment_type=allure.attachment_type.TEXT
                )

            return response

    def get(self, url: str, params: Dict = None, **kwargs) -> Response:
        """GET请求"""
        return self._request("GET", url, params=params, **kwargs)

    def post(self, url: str, data: Dict = None, json: Any = None, **kwargs) -> Response:
        """POST请求"""
        return self._request("POST", url, data=data, json=json, **kwargs)

    def put(self, url: str, data: Dict = None, json: Any = None, **kwargs) -> Response:
        """PUT请求"""
        return self._request("PUT", url, data=data, json=json, **kwargs)

    def delete(self, url: str, **kwargs) -> Response:
        """DELETE请求"""
        return self._request("DELETE", url, **kwargs)


# 全局客户端实例
client = HttpClient()
