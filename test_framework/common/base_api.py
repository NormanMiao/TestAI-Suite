"""
API测试基类
封装通用的HTTP请求方法、断言方法等
"""
import requests


class BaseAPITest:
    """API测试基类"""

    def __init__(self, base_url):
        self.base_url = base_url
        self.session = requests.Session()

    def get(self, url, **kwargs):
        """发送GET请求"""
        return self.session.get(f"{self.base_url}{url}", **kwargs)

    def post(self, url, **kwargs):
        """发送POST请求"""
        return self.session.post(f"{self.base_url}{url}", **kwargs)

    def put(self, url, **kwargs):
        """发送PUT请求"""
        return self.session.put(f"{self.base_url}{url}", **kwargs)

    def delete(self, url, **kwargs):
        """发送DELETE请求"""
        return self.session.delete(f"{self.base_url}{url}", **kwargs)

    def assert_status_code(self, response, expected_code=200):
        """断言响应状态码"""
        assert response.status_code == expected_code, \
            f"期望状态码{expected_code}，实际{response.status_code}"

    def assert_json_contains(self, response, key):
        """断言JSON响应包含指定字段"""
        data = response.json()
        assert key in data, f"响应中不包含字段: {key}"
