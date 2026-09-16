def classify_score(score: object) -> str:
    if not isinstance(score, (int, float)) or isinstance(score, bool):
        return "无效"
    if not 0 <= score <= 100:
        return "无效"
    if score >= 90:
        return "优秀"
    if score >= 80:
        return "良好"
    if score >= 60:
        return "及格"
    return "不及格"

assert classify_score(100) == "优秀"
assert classify_score(90) == "优秀"
assert classify_score(89.9) == "良好"
assert classify_score(80) == "良好"
assert classify_score(60) == "及格"
assert classify_score(59.9) == "不及格"
assert classify_score(0) == "不及格"
assert classify_score(-1) == "无效"
assert classify_score(101) == "无效"
assert classify_score(True) == "无效"
assert classify_score("90") == "无效"
