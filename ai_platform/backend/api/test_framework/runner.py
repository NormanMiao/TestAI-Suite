"""
测试框架执行API
"""
import subprocess
import os
import sys
from pathlib import Path
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional, List
import uuid
import json

router = APIRouter(prefix="/test-framework", tags=["测试框架"])

# 项目根目录
PROJECT_ROOT = Path(__file__).parent.parent.parent.parent.parent
VENV_PYTHON = PROJECT_ROOT / "venv" / "Scripts" / "python.exe"
ERP_TESTS_DIR = PROJECT_ROOT / "erp_tests"
ALLURE_RESULTS_DIR = ERP_TESTS_DIR / "reports" / "allure-results"
ALLURE_REPORT_DIR = ERP_TESTS_DIR / "reports" / "allure-report"

# 存储执行任务
tasks = {}


class RunTestRequest(BaseModel):
    test_type: str = "all"  # all/smoke/api/login/purchase
    markers: Optional[str] = None
    keywords: Optional[str] = None


@router.post("/run")
async def run_tests(req: RunTestRequest):
    """运行测试用例"""
    task_id = str(uuid.uuid4())[:8]

    # 构建pytest命令
    cmd = [
        str(VENV_PYTHON), "-m", "pytest",
        "erp_tests/tests",
        "-v",
        f"--alluredir={ALLURE_RESULTS_DIR}",
        "--clean-alluredir",
        "--tb=short"
    ]

    # 根据测试类型添加参数
    if req.test_type == "smoke":
        cmd.append("-m")
        cmd.append("smoke")
    elif req.test_type == "api":
        cmd.append("-m")
        cmd.append("api")
    elif req.test_type == "demo":
        cmd.append("erp_tests/tests/api/test_demo.py")
    elif req.test_type == "login":
        cmd.append("erp_tests/tests/api/test_login.py")
    elif req.test_type == "purchase":
        cmd.append("erp_tests/tests/api/test_purchase.py")

    if req.markers:
        cmd.extend(["-m", req.markers])
    if req.keywords:
        cmd.extend(["-k", req.keywords])

    tasks[task_id] = {
        "id": task_id,
        "status": "running",
        "cmd": " ".join(cmd),
        "logs": [],
        "result": None
    }

    try:
        # 执行pytest
        proc = subprocess.Popen(
            cmd,
            cwd=str(PROJECT_ROOT),
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            encoding="utf-8",
            errors="ignore"
        )

        # 收集输出
        logs = []
        while True:
            line = proc.stdout.readline()
            if not line:
                break
            line = line.strip()
            if line:
                logs.append(line)
                tasks[task_id]["logs"] = logs[-200:]  # 保留最近200行

        proc.wait()
        return_code = proc.returncode

        # 解析结果
        passed = sum(1 for line in logs if "PASSED" in line)
        failed = sum(1 for line in logs if "FAILED" in line)
        skipped = sum(1 for line in logs if "SKIPPED" in line)
        error = sum(1 for line in logs if "ERROR" in line)
        total = passed + failed + skipped + error

        tasks[task_id]["status"] = "success" if return_code == 0 or (failed == 0 and error == 0) else "failed"
        tasks[task_id]["result"] = {
            "total": total,
            "passed": passed,
            "failed": failed,
            "skipped": skipped,
            "error": error,
            "return_code": return_code
        }

        # 尝试生成Allure报告（如果有allure命令）
        try:
            subprocess.run(
                ["allure", "generate", str(ALLURE_RESULTS_DIR), "-o", str(ALLURE_REPORT_DIR), "--clean"],
                cwd=str(PROJECT_ROOT),
                capture_output=True,
                timeout=30
            )
            tasks[task_id]["allure_available"] = True
        except:
            tasks[task_id]["allure_available"] = False

    except Exception as e:
        tasks[task_id]["status"] = "error"
        tasks[task_id]["error"] = str(e)

    return tasks[task_id]


@router.get("/tasks/{task_id}")
async def get_task_status(task_id: str):
    """获取任务状态"""
    if task_id not in tasks:
        raise HTTPException(status_code=404, detail="任务不存在")
    return tasks[task_id]


@router.get("/status")
async def get_framework_status():
    """获取框架状态"""
    # 检查虚拟环境
    venv_exists = VENV_PYTHON.exists()
    # 检查Allure结果
    allure_results_exists = ALLURE_RESULTS_DIR.exists()
    result_count = len(list(ALLURE_RESULTS_DIR.glob("*.json"))) if allure_results_exists else 0
    # 检查Allure报告
    allure_report_exists = (ALLURE_REPORT_DIR / "index.html").exists()

    return {
        "venv_ready": venv_exists,
        "allure_results_count": result_count,
        "allure_report_ready": allure_report_exists,
        "project_root": str(PROJECT_ROOT)
    }
