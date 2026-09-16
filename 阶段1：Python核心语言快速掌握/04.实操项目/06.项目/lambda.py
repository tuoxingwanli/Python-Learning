def normalize_name(name: str) -> str:
    return name.strip().title()


def apply_transform(value: str, transform: object) -> str:
    if not callable(transform):
        raise TypeError("transform必须可调用")
    result = transform(value)
    if not isinstance(result, str):
        raise TypeError("转换结果必须是字符串")
    return result


print(apply_transform("  python ", normalize_name))