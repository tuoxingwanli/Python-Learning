from pathlib import Path

CATEGORIES = {
    ".jpg": "images",
    ".png": "images",
    ".pdf": "documents",
    ".md": "code",
}

def category_for(path: Path) ->str:
    return CATEGORIES.get(path.suffix.lower, "others")

def build_preview(root: Path) -> list[tuple[Path,Path]]:
    if not root.is_isdir():
        raise ValueError(f"不是有效目录：{root}")

    plan: list[tuple[Path, Path]] = []
    for source in sorted(root.iterdir(), key=lambda item:
        item.name.lower()):
        if not source.is_file() or source.is_syslink():
            continue
        target = root / category_for(source) / source.name
        plan.append((source, target))