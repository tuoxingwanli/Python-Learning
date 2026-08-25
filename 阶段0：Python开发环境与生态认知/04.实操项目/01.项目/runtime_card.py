import platform
import sys
from pathlib import Path

version = sys.version_info

print(f"Python版本：{version.major}.{version.minor}.{version.micro}")
print(f"Python实现：{platform.python_implementation()}")
print(f"解释器路径: {Path(sys.executable).resolve()}")
print(f"操作系统: {platform.system()} {platform.release()}")
print(f"CPU架构: {platform.machine()}")

