"""
测试用例自动发现模块
基于pytest收集指定目录下的所有用例、标记、文件结构
"""
import os
import re
import subprocess
import sys
from pathlib import Path
from typing import List, Dict, Any
from .config import config


def discover_tests(test_dir: str = None) -> Dict[str, Any]:
    """
    自动发现指定目录下的所有测试用例
    返回: {
        "test_dir": 用例目录,
        "files": 用例文件列表,
        "markers": 所有标记列表,
        "total_cases": 总用例数,
        "cases": 用例列表
    }
    """
    if test_dir is None:
        test_dir = config.test_dir

    test_dir = os.path.abspath(test_dir)
    if not os.path.exists(test_dir):
        return {
            "test_dir": test_dir,
            "files": [],
            "markers": [],
            "total_cases": 0,
            "cases": []
        }

    # 收集所有标记
    markers = set()
    files = []
    cases = []

    # 遍历目录找所有test_*.py文件
    for root, _, filenames in os.walk(test_dir):
        for filename in filenames:
            if filename.startswith("test_") and filename.endswith(".py"):
                file_path = os.path.join(root, filename)
                rel_path = os.path.relpath(file_path, test_dir)
                files.append({
                    "name": filename,
                    "path": file_path,
                    "rel_path": rel_path
                })

                # 解析文件内容找标记和用例
                with open(file_path, "r", encoding="utf-8") as f:
                    content = f.read()

                # 找@pytest.mark.xxx标记
                marker_matches = re.findall(r"@pytest\.mark\.(\w+)", content)
                markers.update(marker_matches)

                # 找def test_xxx用例
                case_matches = re.findall(r"def (test_\w+)", content)
                for case_name in case_matches:
                    cases.append({
                        "name": case_name,
                        "file": rel_path,
                        "full_path": f"{rel_path}::{case_name}"
                    })

    # 内置常用标记
    default_markers = ["smoke", "p0", "p1", "p2", "api", "ui", "performance"]
    for m in default_markers:
        markers.add(m)

    return {
        "test_dir": test_dir,
        "files": sorted(files, key=lambda x: x["rel_path"]),
        "markers": sorted(list(markers)),
        "total_cases": len(cases),
        "cases": cases
    }


def get_available_markers(test_dir: str = None) -> List[str]:
    """获取所有可用的标记"""
    result = discover_tests(test_dir)
    return result["markers"]
