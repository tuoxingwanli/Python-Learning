students: dict[str, dict[str, object]] = {}


def normalize_text(value: str) -> str:
    return value.strip()


def is_valid_score(score: float) -> bool:
    return 0 <= score <= 100


def add_student(student_id: str, name: str, score: float) -> bool:
    normalized_id = normalize_text(student_id)
    normalized_name = normalize_text(name)

    if not normalized_id or not normalized_name:
        return False
    if not is_valid_score(score):
        return False
    if normalized_id in students:
        return False

    students[normalized_id] = {
        "name": normalized_name,
        "score": score,
    }
    return True


def update_score(student_id: str, score: float) -> bool:
    normalized_id = normalize_text(student_id)
    if not is_valid_score(score):
        return False

    student = students.get(normalized_id)
    if student is None:
        return False

    student["score"] = score
    return True


def find_student(student_id: str) -> dict[str, object] | None:
    student = students.get(normalize_text(student_id))
    return None if student is None else student.copy()


print("====================")
students.clear()

assert add_student(" S001 ", " 小明 ", 88)
assert not add_student("S001", "重复", 70)
assert not add_student("", "小红", 90)
assert not add_student("S002", "   ", 90)
assert not add_student("S002", "小红", 101)
assert update_score("S001", 95)
assert not update_score("S999", 80)
assert not update_score("S001", -1)

found = find_student(" S001 ")
assert found == {"name": "小明", "score": 95}
assert found is not None
found["name"] = "外部修改"
assert students["S001"]["name"] == "小明"

