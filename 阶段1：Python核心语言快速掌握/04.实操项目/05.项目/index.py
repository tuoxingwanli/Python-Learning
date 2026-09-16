students = [
    {"id": "S001", "name": "小明", "score": 92},
    {"id": "S002", "name": "小红", "score": 58},
    {"id": "S003", "name": "小刚", "score": 80},
]

name_by_id = {
    str(student["id"]): str(student["name"])
    for student in students
}
passed_names = {
    str(student["name"])
    for student in students
    if float(student["score"]) >= 60
}

assert name_by_id == {
    "S001": "小明",
    "S002": "小红",
    "S003": "小刚",
}
assert passed_names == {"小明", "小刚"}


