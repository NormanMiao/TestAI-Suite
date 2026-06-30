"""
需求文档转测试用例 API
"""
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from ...core import llm_client
from ...prompts.req2case import build_req2case_prompt, SYSTEM_PROMPT

router = APIRouter(prefix="/ai-tools", tags=["AI测试工具"])


class Req2CaseRequest(BaseModel):
    requirement: str


class Req2CaseResponse(BaseModel):
    test_cases: str


@router.post("/req2case", response_model=Req2CaseResponse, summary="需求文档转测试用例")
async def req2case(request: Req2CaseRequest):
    """
    根据需求描述生成结构化测试用例

    - **requirement**: 需求描述文本
    """
    try:
        prompt = build_req2case_prompt(request.requirement)
        result = llm_client.chat(prompt, SYSTEM_PROMPT)
        return Req2CaseResponse(test_cases=result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"生成测试用例失败: {str(e)}")
