students: dict[str, dict[str, object]] = {
    "S001": {"name": "小明", "scores": [80.0, 90.0]},
}


def find_student(student_id: str) -> dict[str, object] | None:
    student = students.get(student_id)
    if student is None:
        return None

    scores = student["scores"]
    assert isinstance(scores, list)

    return {
        "name": student["name"],
        "scores": scores.copy(),
    }

found = find_student("S001")
assert found is not None

found_scores = found["scores"]
assert isinstance(found_scores, list)
found_scores.append(100.0)

assert students["S001"]["scores"] == [80.0, 90.0]
