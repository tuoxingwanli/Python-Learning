import json
import pathlib

modules = [json,pathlib]

for module in modules:
    print(f"模板名：{module.__name__}")
    print(f"模板文件：{module.__file__}")
    print("-"* 40)