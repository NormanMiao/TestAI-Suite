"""
测试数据生成 Prompt模板
"""

SYSTEM_PROMPT = """你是一位资深的测试工程师，精通测试数据设计和各种数据格式。
你需要根据用户的需求，生成符合要求的测试数据，覆盖正常场景、边界值、异常场景。

要求：
1. 数据要真实合理，符合业务逻辑
2. 覆盖正常数据、边界值、异常数据、非法数据
3. 数据格式要准确，符合字段类型要求
4. 输出格式清晰，方便直接使用
"""


def build_datagen_prompt(
    schema_desc: str,
    count: int = 10,
    data_type: str = "normal",
    output_format: str = "json"
) -> str:
    """
    构建测试数据生成的Prompt

    Args:
        schema_desc: 字段描述或表结构说明
        count: 生成数据条数
        data_type: 数据类型 normal/boundary/invalid/mixed
        output_format: 输出格式 json/csv/sql
    """
    type_desc = {
        "normal": "正常有效数据，符合所有校验规则",
        "boundary": "边界值数据，包含最大值、最小值、临界值",
        "invalid": "异常/非法数据，包含格式错误、空值、超长、类型错误等",
        "mixed": "混合数据，包含正常、边界、异常各种场景（推荐）"
    }

    format_desc = {
        "json": "JSON数组格式，每个元素是一条数据",
        "csv": "CSV格式，第一行是表头，后面是数据",
        "sql": "SQL INSERT语句，可以直接执行"
    }

    return f"""
请根据以下字段描述，生成测试数据。

## 字段/表结构描述
{schema_desc}

## 生成要求
- 数据条数：{count}条
- 数据类型：{type_desc.get(data_type, type_desc["mixed"])}
- 输出格式：{format_desc.get(output_format, format_desc["json"])}

## 输出要求

### 1. 数据说明
先简要说明生成的数据包含哪些场景，比如：
- 正常数据x条
- 边界值数据x条（包含哪些边界）
- 异常数据x条（包含哪些异常场景）

### 2. 测试数据
然后输出测试数据，严格按照要求的格式输出。

### 3. 使用建议
最后给出测试数据的使用建议，比如：
- 哪些数据用于正向测试
- 哪些数据用于参数校验
- 哪些数据用于异常场景测试

请开始生成：
"""
