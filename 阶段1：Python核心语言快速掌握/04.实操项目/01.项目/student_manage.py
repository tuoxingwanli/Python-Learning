students: dict[str, dict[str, object]] = {}

def add_student(student_id: str, name: str, score: float) -> bool:
    if student_id in students:
        return False
    students[student_id] = {"name": name, "score": score}
    return True

def update_score(student_id: str, score: float) -> bool:
    student = students.get(student_id)
    if student is None:
        return False
    student["score"] = score
    return True

def find_student(student_id: str) -> dict[str, object] | None:
    student = students.get(student_id)
    if student is None:
        return None
    return student.copy()

print(add_student("S001", "小明", 88.0))
print(add_student("S001", "重复学生", 70.0))
print(update_score("S001", 92.0))
print(find_student("S001"))
print(find_student("S999"))

