import importlib.util
import sys

def collect_problems() -> list[str]:
    problems: list[str] = []

    in_virtual_environment = sys.prefix !=sys.base_exec_prefix
    if not in_virtual_environment:
        problems.append("当前未处于虚拟环境")

    if sys.version_info < (3, 12):
        problems.append("Python版本低于3.12")

    if importlib.util.find_spec("pytest") is None:
        problems.append("当前环境中未找到pytest")

    return problems


def main() -> None:
    problems = collect_problems()
    if not problems:
        print("环境检查通过")
        return

    print("发现以下问题：")
    for problem in problems:
        print(f"- {problem}")


if __name__ == "__main__":
    main()

      