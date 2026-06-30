"""
Locust性能测试脚本示例
针对ERP系统的压测脚本
"""
from locust import HttpUser, task, between


class ERPUser(HttpUser):
    """ERP系统压测用户"""

    wait_time = between(1, 3)  # 每个任务之间等待1-3秒

    @task(3)
    def view_homepage(self):
        """访问首页（权重3）"""
        self.client.get("/")

    @task(2)
    def login(self):
        """登录接口（权重2）"""
        self.client.post("/login", json={
            "username": "test_user",
            "password": "test_pass"
        })

    @task(1)
    def view_purchase(self):
        """查看采购单（权重1）"""
        self.client.get("/purchase/list")

    def on_start(self):
        """每个用户启动时执行"""
        # 可以在这里做登录初始化
        pass
