import json
from pathlib import Path


data = {
    "app_name": "学习助手",
    "extensions": [".py", ".md"],
    "enabled": True,
}

path = Path(__file__).parent / "config.json"
with path.open("w", encoding="utf-8") as file:
    json.dump(data, file, ensure_ascii=False, indent=2)
    file.write("\n")