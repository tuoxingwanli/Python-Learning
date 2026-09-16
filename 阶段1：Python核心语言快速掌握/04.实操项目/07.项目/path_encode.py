from pathlib import Path


path = Path(__file__).parent / "note.txt"
path.write_text("你好，Python！\n", encoding="utf-8")
content = path.read_text(encoding="utf-8")
print(content)