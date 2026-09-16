records = [
    {"name": "小明", "score": 92, "active": True},
    {"name": "小红", "score": 58, "active": True},
    {"name": "小刚", "score": 80, "active": False},
]

def is_active(record: dict[str, object]) -> bool:
    return record.get("active") is True

def normalize_record(record: dict[str, object]) -> dict[str, object]:
    name = record["name"]
    score = record["score"]
    if not isinstance(name, str):
        raise TypeError("name必须是字符串")
    if not isinstance(score, (int, float)) or isinstance(score, bool):
        raise TypeError("score必须是数字")
    return {"name": name.strip(), "score": float(score)}

active_records = filter(is_active, records)
normalized_records = map(normalize_record, active_records)
ranked_records = sorted(
    normalized_records,
    key=lambda record: record["score"],
    reverse=True,
)

print(ranked_records)