raw_students = [
    {"id": " S001 ", "name": " 小明 ", "score": 92},
    {"id": "S002", "name": "小红", "score": 58},
    {"id": "S003", "name": "小刚", "score": 80},
]

def normalize_student(student: dict[str, object]) -> dict[str, object]:
    student_id = student["id"]
    name = student["name"]
    score = student["score"]

    if not isinstance(student_id, str):
        raise TypeError("id必须是字符串")
    if not isinstance(name, str):
        raise TypeError("name必须是字符串")
    if not isinstance(score, (int, float)) or isinstance(score, bool):
        raise TypeError("score必须是数字")

    return {
        "id": student_id.strip(),
        "name": name.strip(),
        "score": float(score),
        "passed": score >= 60,
    }

students = [normalize_student(student) for student in raw_students]
passed_names = [
    str(student["name"])
    for student in students
    if student["passed"] is True
]
score_by_id = {
    str(student["id"]): float(student["score"])
    for student in students
}
