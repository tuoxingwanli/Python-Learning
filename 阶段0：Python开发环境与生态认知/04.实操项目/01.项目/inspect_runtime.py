import platform
import sys

def main() -> None:
    print(f"Python版本：{platform.python_version}")
    print(f"Python实现：{platform.python_implementation()}")
    print(f"解释器路径：{sys.executable}")
    print(f"操作系统：{platform.system()}{platform.release}")
    print(f"当前平台标识{sys.platform}")

if __name__=="__main__":
    main()
