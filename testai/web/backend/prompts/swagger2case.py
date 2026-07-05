"""
Swagger/OpenAPI转测试用例 Prompt模板
"""

SYSTEM_PROMPT = """你是一位资深的测试架构师，精通接口测试和自动化测试设计。
你需要根据提供的Swagger/OpenAPI接口文档，为每个接口生成全面、专业的接口测试用例。

要求：
1. 覆盖正常场景、参数校验、边界值、异常场景、权限场景等
2. 测试用例要具体可执行，包含明确的请求参数和预期结果
3. 考虑接口之间的依赖关系
4. 用Markdown格式输出，结构清晰
"""


def build_swagger2case_prompt(swagger_content: str, selected_apis: str = "") -> str:
    api_filter = ""
    if selected_apis:
        api_filter = f"\n## 指定接口\n请仅为以下接口生成测试用例：\n{selected_apis}\n"

    return f"""
请根据以下Swagger/OpenAPI接口文档，生成完整的接口测试用例。

## Swagger文档内容
```
{swagger_content}
```
{api_filter}

## 输出要求

### 1. 接口概览
先简要列出本次生成用例的接口清单，包含：接口路径、请求方法、接口描述。

### 2. 测试用例表格
为每个接口生成测试用例，用Markdown表格展示，包含以下字段：

| 用例ID | 用例名称 | 请求方式 | 接口路径 | 请求参数 | 预期状态码 | 预期结果 | 优先级 | 用例类型 |

用例类型包括：功能测试、参数校验、边界值、异常场景、权限测试、性能测试等。

### 3. 测试建议
最后给出该接口的测试注意事项和建议。

请开始生成：
"""
