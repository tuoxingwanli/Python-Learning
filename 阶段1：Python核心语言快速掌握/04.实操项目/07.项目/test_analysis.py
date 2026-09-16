from pathlib import Path


def analyze_text(path: Path) -> dict[str, int]:
    content = path.read_text(encoding="utf-8")
    lines = content.splitlines()

    return {
        "line_count": len(lines),
        "non_empty_line_count": sum(bool(line.strip()) for line in lines),
        "character_count": len(content),
        "word_count": len(content.split()),
    }


from tempfile import TemporaryDirectory


with TemporaryDirectory() as temp_dir:
    path = Path(temp_dir) / "sample.txt"
    path.write_text("hello Python\n\n你好 世界\n", encoding="utf-8")
    summary = analyze_text(path)

    assert summary["line_count"] == 3
    assert summary["non_empty_line_count"] == 2
    assert summary["character_count"] == len("hello Python\n\n你好 世界\n")
    assert summary["word_count"] == 4
