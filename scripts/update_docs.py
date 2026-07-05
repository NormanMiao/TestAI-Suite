"""
自动更新项目文档脚本
每次git push前自动运行，保持README和实际项目结构一致
"""
import os
from pathlib import Path

PROJECT_ROOT = Path(__file__).parent.parent
README_PATH = PROJECT_ROOT / "README.md"

# 忽略的目录/文件
IGNORE_LIST = {
    ".git", "__pycache__", ".pytest_cache", "venv", "node_modules",
    "*.pyc", "*.pyo", "allure-results", "allure-report", "logs"
}

def generate_tree(path: Path, prefix: str = "", is_root: bool = True) -> str:
    """生成目录树字符串"""
    tree = []
    if is_root:
        tree.append(f"{path.name}/")
    
    # 获取所有子项，过滤忽略项
    items = []
    for item in sorted(path.iterdir()):
        # 忽略隐藏文件和忽略列表
        if item.name.startswith(".") and item.name != ".gitignore":
            continue
        if item.name in IGNORE_LIST:
            continue
        if item.suffix in {".pyc", ".pyo"}:
            continue
        items.append(item)
    
    # 目录在前，文件在后
    dirs = [i for i in items if i.is_dir()]
    files = [i for i in items if i.is_file()]
    items = dirs + files
    
    for i, item in enumerate(items):
        is_last = i == len(items) - 1
        connector = "└── " if is_last else "├── "
        if item.is_dir():
            tree.append(f"{prefix}{connector}{item.name}/")
            extension = "    " if is_last else "│   "
            tree.append(generate_tree(item, prefix + extension, is_root=False))
        else:
            tree.append(f"{prefix}{connector}{item.name}")
    
    return "\n".join(tree)


def update_readme():
    """更新README中的项目结构部分"""
    if not README_PATH.exists():
        print("README.md not found, skip update")
        return
    
    with open(README_PATH, "r", encoding="utf-8") as f:
        content = f.read()
    
    # 生成新的目录树
    tree = generate_tree(PROJECT_ROOT)
    new_structure = f"## 📁 项目结构\n```\n{tree}\n```"
    
    # 替换旧的项目结构部分
    import re
    pattern = r"## 📁 项目结构\n```[\s\S]*?```"
    if re.search(pattern, content):
        content = re.sub(pattern, new_structure, content)
        print("Updated project structure in README")
    else:
        # 如果没找到，在合适位置插入
        insert_pos = content.find("## 🚀 快速开始")
        if insert_pos != -1:
            content = content[:insert_pos] + new_structure + "\n\n" + content[insert_pos:]
            print("Inserted project structure to README")
    
    with open(README_PATH, "w", encoding="utf-8") as f:
        f.write(content)
    
    print("README update completed")


if __name__ == "__main__":
    update_readme()
