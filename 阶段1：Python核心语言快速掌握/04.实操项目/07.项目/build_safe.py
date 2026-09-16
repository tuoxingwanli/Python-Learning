from pathlib import Path


CATEGORIES = {
    ".jpg": "images",
    ".png": "images",
    ".pdf": "documents",
    ".md": "documents",
    ".py": "code",
}


def category_for(path: Path) -> str:
    return CATEGORIES.get(path.suffix.lower(), "others")


def build_safe_preview(root: Path) -> list[dict[str, object]]:
    if not root.is_dir():
        raise ValueError(f"不是有效目录: {root}")

    category_names = set(CATEGORIES.values()) | {"others"}
    plans: list[dict[str, object]] = []
    reserved_targets: set[Path] = set()

    for source in sorted(root.iterdir(), key=lambda item: item.name.lower()):
        if source.name.startswith("."):
            continue
        if source.is_symlink() or not source.is_file():
            continue
        if source.parent.name in category_names:
            continue

        target = root / category_for(source) / source.name
        status = "ready"
        reason = "可执行"

        if target.exists():
            status = "conflict"
            reason = "目标已存在"
        elif target in reserved_targets:
            status = "conflict"
            reason = "计划内目标重名"
        else:
            reserved_targets.add(target)

        plans.append({
            "source": source,
            "target": target,
            "status": status,
            "reason": reason,
        })

    return plans

from tempfile import TemporaryDirectory


with TemporaryDirectory() as temp_dir:
    root = Path(temp_dir)
    (root / "photo.JPG").write_bytes(b"image")
    (root / "notes.md").write_text("notes", encoding="utf-8")
    (root / ".hidden").write_text("secret", encoding="utf-8")
    (root / "images").mkdir()
    (root / "images" / "photo.JPG").write_bytes(b"existing")

    before = sorted(str(path.relative_to(root)) for path in root.rglob("*"))
    plan = build_safe_preview(root)
    after = sorted(str(path.relative_to(root)) for path in root.rglob("*"))

    assert before == after
    assert len(plan) == 2
    photo_plan = next(item for item in plan if item["source"] == root / "photo.JPG")
    assert photo_plan["status"] == "conflict"
