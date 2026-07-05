# TestAI Suite
AI驱动的企业级测试工具集，一站式测试平台，可直接用于测试开发能力展示。

## ✨ 核心功能
### 🤖 AI测试工具
- **需求转测试用例**：输入需求描述，AI自动生成标准Markdown格式测试用例
- **Swagger转测试用例**：支持Swagger JSON/URL自动拉取，一键生成接口测试用例
- **测试数据生成**：支持自定义数据量、数据类型（正常/边界/异常）、输出格式（JSON/CSV/SQL）

### 🧪 自动化测试框架
基于Pytest二次封装的企业级通用测试框架，框架与业务完全解耦：
- ✅ 自动用例发现：自动扫描测试目录，识别测试文件、标记、用例
- ✅ 灵活执行：支持多文件选择、标记筛选、关键字筛选、失败重跑
- ✅ 统一封装：HTTP客户端、统一断言、自动日志、Allure步骤自动记录
- ✅ 可视化报告：执行完自动生成Allure可视化测试报告
- ✅ AI报告总结：执行完AI自动分析结果，生成专业测试总结（概览/失败分析/风险/建议）

### 📚 测试知识库
- AI测试基础概念与最佳实践
- ECDD五阶段测试方法论（Define->Plan->Elaborate->Scope->Implement）

## 📁 项目结构
```
TestAI-Suite/
├── docs/
│   ├── ai_testing/
│   │   ├── 01-基础概念与使用指南.md
│   │   └── 02-ECDD测试方法论.md
│   ├── methodology/
│   │   └── README.md
│   └── performance/

├── examples/
│   ├── data/

│   ├── reports/

│   ├── tests/
│   │   ├── api/
│   │   │   ├── test_demo.py
│   │   │   ├── test_login.py
│   │   │   └── test_purchase.py
│   │   └── ui/

│   ├── conftest.py
│   └── pytest.ini
├── performance/
│   └── locustfile.py
├── reports/

├── scripts/
│   └── update_docs.py
├── testai/
│   ├── cli/

│   ├── core/
│   │   ├── __init__.py
│   │   ├── assertions.py
│   │   ├── base_api.py
│   │   ├── client.py
│   │   ├── config.py
│   │   ├── logger.py
│   │   └── test_discovery.py
│   ├── plugins/

│   ├── web/
│   │   ├── backend/
│   │   │   ├── api/
│   │   │   │   ├── ai_tools/
│   │   │   │   │   ├── __init__.py
│   │   │   │   │   ├── datagen.py
│   │   │   │   │   ├── req2case.py
│   │   │   │   │   └── swagger2case.py
│   │   │   │   ├── test_framework/
│   │   │   │   │   └── runner.py
│   │   │   │   └── __init__.py
│   │   │   ├── core/
│   │   │   │   ├── __init__.py
│   │   │   │   ├── config.py
│   │   │   │   └── llm_client.py
│   │   │   ├── prompts/
│   │   │   │   ├── __init__.py
│   │   │   │   ├── datagen.py
│   │   │   │   ├── req2case.py
│   │   │   │   └── swagger2case.py
│   │   │   ├── __init__.py
│   │   │   └── main.py
│   │   └── frontend/
│   │       └── index.html
│   └── __init__.py
├── user_tests/
│   ├── conftest.py
│   └── test_example.py
├── .gitignore
├── config.yaml
├── README.md
└── requirements.txt
```

## 🚀 快速开始
### 环境要求
- Python 3.10+
- Java 8+（Allure报告依赖）
- Allure命令行（已通过winget安装）

### 1. 安装依赖
```powershell
# 创建虚拟环境
python -m venv venv
# 激活虚拟环境
.\venv\Scripts\Activate.ps1
# 安装依赖
pip install -r requirements.txt
# 安装失败重跑插件
pip install pytest-rerunfailures
```

### 2. 启动服务
```powershell
# 直接启动（不需要激活虚拟环境）
.\venv\Scripts\python.exe -m uvicorn testai.web.backend.main:app --host 0.0.0.0 --port 8080
```

### 3. 访问平台
打开浏览器访问：http://localhost:8080
- 健康检查：http://localhost:8080/health
- Allure报告地址：http://localhost:8080/allure-report/index.html

## 📝 使用说明
### 编写测试用例
在`user_tests/`目录下创建`test_*.py`文件，按Pytest规范写用例即可，框架会自动识别：
```python
import allure
from testai.core import client, assertions

@allure.feature("示例模块")
class TestExample:
    @allure.title("GET请求示例")
    def test_get_example(self):
        with allure.step("发送请求"):
            resp = client.get("/get", params={"key": "value"})
        with allure.step("断言结果"):
            assertions.assert_status_code(resp, 200)
            assertions.assert_response_time(resp, 10000)
```

### 执行测试
1. 打开「自动化测试」->「接口自动化执行」页面
2. 选择要执行的测试文件（支持多选）
3. 可选：按标记筛选、关键字筛选、设置失败重跑次数
4. 点击「开始执行测试」，实时查看执行日志
5. 执行完可以查看Allure报告，或点击「AI总结报告」获取专业分析

## 🛠 技术栈
- **后端**：Python + FastAPI + Pytest + Allure
- **前端**：Vue3 CDN + Element Plus
- **AI能力**：豆包大模型（火山引擎方舟API）
- **其他**：httpx/requests（HTTP请求）、PyYAML（配置）

## 📄 证书
MIT
