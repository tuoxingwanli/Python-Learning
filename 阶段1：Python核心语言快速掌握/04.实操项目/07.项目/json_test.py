import json
from pathlib import Path


def validate_categories(value: object) -> dict[str, list[str]]:
    if not isinstance(value, dict):
        raise ValueError("categories必须是字典")

    result: dict[str, list[str]] = {}
    for category, extensions in value.items():
        if not isinstance(category, str) or not category.strip():
            raise ValueError("分类名必须是非空字符串")
        if not isinstance(extensions, list) or not extensions:
            raise ValueError(f"分类{category}的扩展名必须是非空列表")
        if not all(isinstance(item, str) and item.strip() for item in extensions):
            raise ValueError(f"分类{category}包含无效扩展名")

        normalized = []
        for extension in extensions:
            cleaned = extension.strip().lower()
            if not cleaned.startswith("."):
                cleaned = f".{cleaned}"
            normalized.append(cleaned)

        if len(normalized) != len(set(normalized)):
            raise ValueError(f"分类{category}包含重复扩展名")
        result[category.strip()] = normalized

    return result


def load_config(path: Path) -> dict[str, object]:
    try:
        content = path.read_text(encoding="utf-8")
    except FileNotFoundError as error:
        raise ValueError(f"配置文件不存在: {path}") from error
    except PermissionError as error:
        raise ValueError(f"无权读取配置文件: {path}") from error
    except UnicodeDecodeError as error:
        raise ValueError(f"配置文件不是有效UTF-8: {path}") from error

    try:
        raw = json.loads(content)
    except json.JSONDecodeError as error:
        raise ValueError(
            f"JSON格式错误，第{error.lineno}行第{error.colno}列"
        ) from error

    if not isinstance(raw, dict):
        raise ValueError("配置根节点必须是字典")

    source_dir = raw.get("source_dir")
    if not isinstance(source_dir, str) or not source_dir.strip():
        raise ValueError("source_dir必须是非空字符串")

    categories = validate_categories(raw.get("categories"))
    return {
        "source_dir": source_dir.strip(),
        "categories": categories,
    }

from tempfile import TemporaryDirectory


with TemporaryDirectory() as temp_dir:
    path = Path(temp_dir) / "config.json"
    path.write_text(
        json.dumps(
            {
                "source_dir": " ./downloads ",
                "categories": {"images": ["JPG", ".png"]},
            },
            ensure_ascii=False,
        ),
        encoding="utf-8",
    )
    config = load_config(path)
    assert config == {
        "source_dir": "./downloads",
        "categories": {"images": [".jpg", ".png"]},
    }
