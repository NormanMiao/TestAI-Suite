# TestAI Suite - AI驱动的企业级测试平台

> 一站式AI测试解决方案，集AI测试用例生成、自动化测试框架、性能测试方案、测试知识库于一体

## ✨ 项目亮点

- 🤖 **AI驱动**：基于大模型的测试用例智能生成，需求文档一键转结构化用例
- 🧪 **完整框架**：企业级自动化测试框架，支持接口、UI多类型测试
- ⚡ **性能测试**：分布式性能压测方案，实时监控与瓶颈分析
- 📚 **知识沉淀**：内置测试方法论与最佳实践知识库
- 🎯 **真实场景验证**：已在ERP系统中落地验证，开箱即用

## 🛠️ 技术栈

| 分类 | 技术 |
|------|------|
| **后端框架** | Python + FastAPI |
| **大模型** | 字节跳动豆包大模型（Doubao） |
| **测试框架** | Pytest + Allure |
| **性能测试** | Locust |
| **前端** | Vue3 + Axios |
| **数据处理** | Pandas + OpenPyXL |
| **部署** | Uvicorn |

## 📁 项目结构

```
TestAI-Suite/
├── ai_platform/              # 🎯 AI测试工具平台（Web应用）
│   ├── backend/
│   │   ├── api/              # API路由层
│   │   │   ├── ai_tools/     # AI测试工具相关接口
│   │   │   └── test_framework/  # 测试框架相关接口
│   │   ├── core/             # 核心模块
│   │   │   ├── config.py     # 配置管理
│   │   │   └── llm_client.py # 大模型客户端封装
│   │   ├── services/         # 业务逻辑层
│   │   ├── prompts/          # Prompt模板库
│   │   └── main.py           # FastAPI应用入口
│   └── frontend/             # 前端页面
│       └── index.html        # 单页应用
│
├── test_framework/           # 🧪 通用自动化测试框架
│   ├── common/               # 公共基类与工具
│   │   ├── base_api.py       # API测试基类
│   │   ├── base_ui.py        # UI测试基类
│   │   └── utils.py          # 工具函数集合
│   ├── config/               # 配置文件
│   │   ├── config.yaml       # 多环境配置
│   │   └── conftest.py       # Pytest配置
│   ├── data/                 # 测试数据
│   └── utils/                # 辅助工具
│
├── erp_tests/                # 🏢 ERP系统测试项目（框架演示）
│   ├── tests/                # 测试用例
│   │   ├── api/              # 接口测试用例
│   │   └── ui/               # UI测试用例
│   ├── data/                 # ERP专属测试数据
│   └── reports/              # 测试报告输出
│
├── performance/              # ⚡ 性能测试
│   ├── locustfile.py         # Locust压测脚本
│   └── reports/              # 性能测试报告
│
├── docs/                     # 📚 测试知识库
│   ├── methodology/          # 测试方法论
│   ├── ai_testing/           # AI测试实践指南
│   └── performance/          # 性能测试指南
│
├── examples/                 # 📝 示例文件
│
├── requirements.txt          # Python依赖
├── README.md                 # 项目说明
└── .gitignore                # Git忽略配置
```

## 🚀 快速开始

### 环境要求

- Python 3.9+
- pip

### 安装依赖

```bash
# 创建虚拟环境（推荐）
python -m venv venv

# 激活虚拟环境
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# 安装依赖
pip install -r requirements.txt
```

### 配置API Key

编辑 `ai_platform/backend/core/config.py`，填入你的豆包API Key：

```python
ARK_API_KEY = "your-api-key-here"
ARK_ENDPOINT_ID = "doubao-pro-32k"  # 或你的推理接入点ID
```

### 启动AI平台服务

```bash
python -m uvicorn ai_platform.backend.main:app --host 0.0.0.0 --port 8080
```

访问 http://localhost:8080 即可使用Web界面。

### 运行测试框架示例

```bash
cd erp_tests
pytest tests/api/ -v --alluredir=reports/allure-results
```

### 运行性能测试

```bash
cd performance
locust -f locustfile.py
```

## 📦 模块说明

### 1. AI测试工具平台 (ai_platform)

基于Web的可视化测试工具集，目前已实现：

- ✅ **需求转测试用例**：输入需求描述，AI自动生成结构化测试用例
- 🔄 Swagger转用例（开发中）
- 🔄 测试用例智能调优（开发中）
- 🔄 测试数据生成（开发中）
- 🔄 测试报告总结（开发中）

### 2. 通用测试框架 (test_framework)

企业级自动化测试框架，具备以下特性：

- 分层设计：基类 → 用例 → 数据，清晰解耦
- 数据驱动：支持YAML/Excel多格式测试数据
- 多环境支持：开发、测试、生产环境一键切换
- 丰富断言：内置常用断言方法
- Allure报告：美观的可视化测试报告

### 3. ERP系统测试 (erp_tests)

基于新页ERP系统的真实测试项目，作为测试框架的演示案例：

- 采购、销售、库存、财务等模块测试
- 接口自动化测试示例
- 业务场景集成测试

### 4. 性能测试 (performance)

基于Locust的分布式性能测试方案：

- 多场景压测脚本
- 实时性能监控
- 瓶颈分析与优化建议

### 5. 测试知识库 (docs)

沉淀测试方法论与最佳实践：

- 测试设计方法论
- AI测试实践指南
- 性能测试优化技巧
- 自动化测试最佳实践

## 🗺️ 开发路线图

### 第一阶段：基础能力 ✅
- [x] 项目骨架搭建
- [x] FastAPI后端服务
- [x] 前端Web界面
- [x] 需求转测试用例功能

### 第二阶段：测试框架
- [ ] 通用测试框架核心
- [ ] ERP系统接口测试示例
- [ ] Allure测试报告集成
- [ ] 测试报告可视化展示

### 第三阶段：性能测试
- [ ] Locust压测脚本
- [ ] ERP接口压测Demo
- [ ] 性能监控图表

### 第四阶段：能力扩展
- [ ] Swagger转测试用例
- [ ] 测试用例智能调优
- [ ] 测试数据生成器
- [ ] 测试知识库完善

## 📄 License

MIT License

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

---

**Made with ❤️ by TestAI Suite Team**
