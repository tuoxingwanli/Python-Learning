import csv
from pathlib import Path


def read_score_report(
    path: Path,
) -> tuple[list[dict[str, object]], list[dict[str, object]], float | None]:
    valid: list[dict[str, object]] = []
    errors: list[dict[str, object]] = []
    required_fields = {"id", "name", "score"}

    with path.open("r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        actual_fields = set(reader.fieldnames or [])
        missing = required_fields - actual_fields
        if missing:
            raise ValueError(f"CSV缺少字段: {sorted(missing)}")

        for row_number, row in enumerate(reader, start=2):
            student_id = (row.get("id") or "").strip()
            name = (row.get("name") or "").strip()
            raw_score = (row.get("score") or "").strip()

            if not any((student_id, name, raw_score)):
                continue

            try:
                score = float(raw_score)
            except ValueError:
                errors.append({"row": row_number, "reason": "成绩不是数字"})
                continue

            if not student_id or not name:
                errors.append({"row": row_number, "reason": "学号或姓名为空"})
                continue
            if not 0 <= score <= 100:
                errors.append({"row": row_number, "reason": "成绩超出0到100"})
                continue

            valid.append({"id": student_id, "name": name, "score": score})

    average = (
        sum(float(record["score"]) for record in valid) / len(valid)
        if valid
        else None
    )
    return valid, errors, average

from tempfile import TemporaryDirectory


with TemporaryDirectory() as temp_dir:
    path = Path(temp_dir) / "scores.csv"
    path.write_text(
        "id,name,score\n"
        "S001,小明,90\n"
        "S002,小红,not-a-number\n"
        "S003,小刚,110\n"
        ",,\n"
        "S004,小李,80\n",
        encoding="utf-8",
    )

    valid, errors, average = read_score_report(path)
    assert len(valid) == 2
    assert len(errors) == 2
    assert errors[0]["row"] == 3
    assert errors[1]["row"] == 4
    assert average == 85.0

