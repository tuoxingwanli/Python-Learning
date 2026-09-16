def decide_access(
    age: int,
    *,
    blocked: bool,
    has_guardian: bool,
) -> str:
    if age >= 18 and not blocked:
        return "allowed"
    elif age >= 16 and has_guardian:
        return "guardian-required"
    else:
        return "denied"

assert decide_access(20, blocked=False, has_guardian=False) == "allowed"
assert decide_access(16, blocked=True, has_guardian=True) == "guardian-required"
assert decide_access(15, blocked=False, has_guardian=True) == "denied"
