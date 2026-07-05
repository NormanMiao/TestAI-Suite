"""
测试数据生成 API
"""
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from typing import Optional

from ...core import llm_client
from ...prompts.datagen import build_datagen_prompt, SYSTEM_PROMPT

router = APIRouter(prefix="/ai-tools", tags=["AI测试工具"])


class DataGenRequest(BaseModel):
    schema_desc: str = Field(..., description="字段描述或表结构说明")
    count: int = Field(10, description="生成数据条数", ge=1, le=100)
    data_type: str = Field("mixed", description="数据类型：normal/boundary/invalid/mixed")
    output_format: str = Field("json", description="输出格式：json/csv/sql")


class DataGenResponse(BaseModel):
    test_data: str
    data_summary: Optional[str] = None


@router.post("/datagen", response_model=DataGenResponse, summary="测试数据生成")
async def generate_test_data(request: DataGenRequest):
    """
    根据字段描述智能生成测试数据

    - **schema_desc**: 字段描述或表结构说明
    - **count**: 生成数据条数（1-100）
    - **data_type**: 数据类型（normal正常/boundary边界值/invalid异常/mixed混合）
    - **output_format**: 输出格式（json/csv/sql）
    """
    try:
        if not request.schema_desc.strip():
            raise HTTPException(status_code=400, detail="请输入字段描述")

        if request.data_type not in ["normal", "boundary", "invalid", "mixed"]:
            request.data_type = "mixed"

        if request.output_format not in ["json", "csv", "sql"]:
            request.output_format = "json"

        # 调用大模型生成数据
        prompt = build_datagen_prompt(
            schema_desc=request.schema_desc,
            count=request.count,
            data_type=request.data_type,
            output_format=request.output_format
        )
        result = llm_client.chat(prompt, SYSTEM_PROMPT)

        return DataGenResponse(test_data=result)

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"生成测试数据失败: {str(e)}")
