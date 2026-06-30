"""
TestAI Suite - AI驱动的企业级测试工具集
主入口文件
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import os

from .api.ai_tools import req2case_router, swagger2case_router, datagen_router
from .api.test_framework.runner import router as test_framework_router
from pathlib import Path

# 创建FastAPI应用
app = FastAPI(
    title="TestAI Suite",
    description="AI驱动的企业级测试工具集 - 需求转用例、Swagger转用例、测试数据生成、性能测试等",
    version="1.0.0",
)

# CORS配置
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 注册路由
app.include_router(req2case_router)
app.include_router(swagger2case_router)
app.include_router(datagen_router)
app.include_router(test_framework_router)

# 静态文件服务 - 前端页面
frontend_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "frontend")

# Allure报告目录
allure_report_dir = Path(__file__).parent.parent.parent / "erp_tests" / "reports" / "allure-report"
allure_results_dir = Path(__file__).parent.parent.parent / "erp_tests" / "reports" / "allure-results"
# 确保目录存在
allure_report_dir.mkdir(parents=True, exist_ok=True)
allure_results_dir.mkdir(parents=True, exist_ok=True)


@app.get("/", summary="首页")
async def root():
    """首页 - 返回前端页面"""
    return FileResponse(os.path.join(frontend_dir, "index.html"))


# 挂载静态文件
app.mount("/static", StaticFiles(directory=frontend_dir), name="static")

# 挂载Allure报告
app.mount("/allure-report", StaticFiles(directory=str(allure_report_dir), html=True), name="allure-report")


@app.get("/health", summary="健康检查")
async def health_check():
    """健康检查接口"""
    return {"status": "ok", "service": "TestAI Suite"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8080)
