from pathlib import Path

print("当前工作目录:", Path.cwd())
print("脚本目录:", Path(__file__).resolve().parent)