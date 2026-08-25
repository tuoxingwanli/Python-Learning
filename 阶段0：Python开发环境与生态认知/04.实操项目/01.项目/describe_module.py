import importlib
from types import ModuleType


def show_module_location(module: ModuleType) -> None:
    location = getattr(module, "__file__", None)
    if location is None:
        print(f"{module.__name__}: 没有普通文件位置，可能是内置模块")
    else:
        print(f"{module.__name__}: {location}")


def describe_module(name: str) -> None:
    try:
        module = importlib.import_module(name)
    except ModuleNotFoundError as error:
        print(f"{name}: 导入失败，{error}")
        return

    show_module_location(module)


for module_name in ("json", "sys", "module_that_does_not_exist"):
    describe_module(module_name)
