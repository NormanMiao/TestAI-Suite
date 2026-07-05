"""
测试框架通用执行API
支持任意目录、任意标记、任意关键字的用例执行
"""
import subprocess
import os
from pathlib import Path
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional, List
import uuid

from testai.core import config, discover_tests
from ...core.llm_client import llm_client

router = APIRouter(prefix="/test-framework", tags=["测试框架"])

# 项目根目录
PROJECT_ROOT = config.root_dir
VENV_PYTHON = Path(PROJECT_ROOT) / "venv" / "Scripts" / "python.exe"
ALLURE_RESULTS_DIR = config.allure_results_dir
ALLURE_REPORT_DIR = config.allure_report_dir

# 存储执行任务
tasks = {}


class RunTestRequest(BaseModel):
    test_path: Optional[str] = None  # 用例路径（目录/文件/具体用例），默认用配置的test_dir
    markers: Optional[str] = None    # 标记筛选，比如 "smoke and p0"
    keywords: Optional[str] = None   # 关键字筛选
    reruns: int = 0                  # 失败重跑次数
    generate_report: bool = True     # 是否生成Allure报告


@router.get("/discover")
async def get_test_cases():
    """自动发现所有测试用例、标记、文件"""
    # 先发现用户目录的用例
    user_tests = discover_tests(config.test_dir)
    # 再发现示例用例
    example_dir = os.path.join(PROJECT_ROOT, "examples")
    example_tests = discover_tests(example_dir)

    return {
        "user_tests": user_tests,
        "example_tests": example_tests,
        "default_test_dir": config.test_dir
    }


@router.post("/run")
async def run_tests(req: RunTestRequest):
    """通用执行测试用例"""
    task_id = str(uuid.uuid4())[:8]

    # 确定执行路径（支持多文件空格分隔）
    raw_test_path = req.test_path or config.test_dir
    # 按空格分割成多个路径
    path_list = [p.strip() for p in raw_test_path.split() if p.strip()]
    # 处理每个路径：相对路径转绝对路径，检查是否存在
    abs_path_list = []
    for p in path_list:
        if not os.path.isabs(p):
            abs_p = os.path.join(PROJECT_ROOT, p)
        else:
            abs_p = p
        if not os.path.exists(abs_p):
            raise HTTPException(status_code=400, detail=f"用例路径不存在: {abs_p}")
        abs_path_list.append(abs_p)

    # 构建pytest命令
    cmd = [
        str(VENV_PYTHON), "-m", "pytest",
        *abs_path_list,  # 展开所有路径
        "-v",
        f"--alluredir={ALLURE_RESULTS_DIR}",
        "--clean-alluredir",
        "--tb=short"
    ]

    # 标记筛选
    if req.markers:
        cmd.extend(["-m", req.markers])
    # 关键字筛选
    if req.keywords:
        cmd.extend(["-k", req.keywords])
    # 失败重跑
    if req.reruns > 0:
        cmd.extend(["--reruns", str(req.reruns)])

    tasks[task_id] = {
        "id": task_id,
        "status": "running",
        "cmd": " ".join(cmd),
        "test_path": " ".join(abs_path_list),
        "logs": [],
        "result": None
    }

    try:
        # 执行pytest，自动设置PYTHONPATH确保能导入项目包
        env = os.environ.copy()
        env["PYTHONPATH"] = str(PROJECT_ROOT) + os.pathsep + env.get("PYTHONPATH", "")
        # 刷新环境变量找allure命令
        env["Path"] = env.get("Path", "") + ";" + os.path.join(os.environ.get("USERPROFILE", ""), "scoop", "shims")
        
        proc = subprocess.Popen(
            cmd,
            cwd=str(PROJECT_ROOT),
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            encoding="utf-8",
            errors="ignore",
            env=env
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
                tasks[task_id]["logs"] = logs[-300:]  # 保留最近300行

        proc.wait()
        return_code = proc.returncode

        # 解析结果
        passed = sum(1 for line in logs if "PASSED" in line)
        failed = sum(1 for line in logs if "FAILED" in line)
        skipped = sum(1 for line in logs if "SKIPPED" in line)
        error = sum(1 for line in logs if "ERROR" in line)
        total = passed + failed + skipped + error

        tasks[task_id]["status"] = "success" if (failed == 0 and error == 0) else "failed"
        tasks[task_id]["result"] = {
            "total": total,
            "passed": passed,
            "failed": failed,
            "skipped": skipped,
            "error": error,
            "return_code": return_code
        }

        # 生成Allure报告
        tasks[task_id]["allure_available"] = False
        if req.generate_report:
            try:
                subprocess.run(
                    ["allure", "generate", str(ALLURE_RESULTS_DIR), "-o", str(ALLURE_REPORT_DIR), "--clean"],
                    cwd=str(PROJECT_ROOT),
                    capture_output=True,
                    timeout=60,
                    env=env
                )
                tasks[task_id]["allure_available"] = True
            except Exception as e:
                tasks[task_id]["allure_error"] = str(e)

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
    allure_results_exists = Path(ALLURE_RESULTS_DIR).exists()
    result_count = len(list(Path(ALLURE_RESULTS_DIR).glob("*.json"))) if allure_results_exists else 0
    # 检查Allure报告
    allure_report_exists = (Path(ALLURE_REPORT_DIR) / "index.html").exists()
    # 发现用例数
    user_test_info = discover_tests(config.test_dir)
    example_test_info = discover_tests(os.path.join(PROJECT_ROOT, "examples"))

    return {
        "venv_ready": venv_exists,
        "allure_results_count": result_count,
        "allure_report_ready": allure_report_exists,
        "project_root": str(PROJECT_ROOT),
        "test_dir": config.test_dir,
        "user_test_count": user_test_info["total_cases"],
        "example_test_count": example_test_info["total_cases"]
    }


class SummaryRequest(BaseModel):
    task_id: str


@router.post("/summary")
async def generate_report_summary(req: SummaryRequest):
    """AI生成测试报告总结"""
    if req.task_id not in tasks:
        raise HTTPException(status_code=404, detail="任务不存在")

    task = tasks[req.task_id]
    if task["status"] == "running":
        raise HTTPException(status_code=400, detail="测试还在执行中，请执行完成后再生成总结")

    # 构造prompt
    result = task.get("result", {})
    logs = task.get("logs", [])
    # 只取最后50行日志，避免太长
    logs_str = "\n".join(logs[-50:])

    prompt = f"""
请根据以下测试执行结果，生成一份简洁专业的测试报告总结：

测试执行基本信息：
- 总用例数：{result.get('total', 0)}
- 通过：{result.get('passed', 0)}
- 失败：{result.get('failed', 0)}
- 跳过：{result.get('skipped', 0)}
- 错误：{result.get('error', 0)}
- 执行状态：{'成功' if task['status'] == 'success' else '失败'}

执行日志（最后50行）：
{logs_str}

请按以下格式输出：
1. 测试概览：一句话总结本次测试结果，通过率多少
2. 失败分析：如果有失败/错误用例，分析可能的原因（从日志看）
3. 风险提示：本次测试存在的风险点
4. 后续建议：接下来应该做什么

要求：简洁专业，不要废话，用Markdown格式输出。
"""

    try:
        summary = llm_client.chat(
            prompt,
            system_prompt="你是一个专业的测试工程师，擅长分析测试结果并生成专业的测试报告总结，语言简洁专业，重点突出。"
        )
        return {
            "task_id": req.task_id,
            "summary": summary
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"生成总结失败: {str(e)}")
