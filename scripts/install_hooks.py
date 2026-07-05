"""
安装Git pre-push hook，每次push前自动更新文档
运行方式：python scripts/install_hooks.py
"""
import os
from pathlib import Path

PROJECT_ROOT = Path(__file__).parent.parent
HOOKS_DIR = PROJECT_ROOT / ".git" / "hooks"
PRE_PUSH_PATH = HOOKS_DIR / "pre-push"

HOOK_CONTENT = r'''#!/bin/sh
echo "Auto updating README before push..."
./venv/Scripts/python.exe scripts/update_docs.py
git add README.md
echo "README updated, continue push..."
exit 0
'''

def install_hooks():
    if not HOOKS_DIR.exists():
        print("Git hooks directory not found, please init git first")
        return
    
    with open(PRE_PUSH_PATH, "w", encoding="utf-8") as f:
        f.write(HOOK_CONTENT)
    
    # Windows下设置可执行权限（Git for Windows需要）
    os.chmod(PRE_PUSH_PATH, 0o755)
    print("Pre-push hook installed successfully!")
    print("Now every time you run `git push`, README will be auto updated.")

if __name__ == "__main__":
    install_hooks()
