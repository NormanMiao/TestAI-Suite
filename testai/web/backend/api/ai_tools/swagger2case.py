"""
Swagger/OpenAPI转测试用例 API
"""
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from typing import Optional
import httpx

from ...core import llm_client
from ...prompts.swagger2case import build_swagger2case_prompt, SYSTEM_PROMPT

router = APIRouter(prefix="/ai-tools", tags=["AI测试工具"])


class Swagger2CaseRequest(BaseModel):
    swagger_content: Optional[str] = Field(None, description="Swagger/OpenAPI文档内容（JSON/YAML格式）")
    swagger_url: Optional[str] = Field(None, description="Swagger文档URL地址")
    selected_apis: Optional[str] = Field("", description="指定要生成用例的接口（可选）")


class Swagger2CaseResponse(BaseModel):
    test_cases: str
    api_summary: Optional[str] = None


@router.post("/swagger2case", response_model=Swagger2CaseResponse, summary="Swagger转测试用例")
async def swagger2case(request: Swagger2CaseRequest):
    """
    根据Swagger/OpenAPI文档生成接口测试用例

    - **swagger_content**: 直接粘贴的Swagger文档内容
    - **swagger_url**: Swagger文档URL地址（二选一）
    - **selected_apis**: 指定接口（可选，为空则生成所有接口）
    """
    try:
        swagger_content = request.swagger_content

        # 如果提供了URL，先去拉取文档
        if request.swagger_url and not swagger_content:
            async with httpx.AsyncClient(timeout=30) as client:
                resp = await client.get(request.swagger_url)
                if resp.status_code != 200:
                    raise HTTPException(status_code=400, detail=f"无法获取Swagger文档，状态码：{resp.status_code}")
                swagger_content = resp.text

        if not swagger_content:
            raise HTTPException(status_code=400, detail="请提供Swagger文档内容或URL")

        # 简单校验内容长度
        if len(swagger_content) > 50000:
            swagger_content = swagger_content[:50000] + "\n...（内容过长，已截断）"

        # 调用大模型生成用例
        prompt = build_swagger2case_prompt(swagger_content, request.selected_apis)
        result = llm_client.chat(prompt, SYSTEM_PROMPT)

        return Swagger2CaseResponse(test_cases=result)

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"生成测试用例失败: {str(e)}")
