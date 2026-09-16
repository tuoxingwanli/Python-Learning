def unique_in_order(items: list[object]) -> list[object]:
    seen:set[object] = set()
    result: list[object] = []

    for item in items:
        if item in seen:
            continue
        seen.add(item)
        result.append(item)

    return result

assert unique_in_order([3, 1, 3, 2, 1]) == [3, 1, 2]
assert unique_in_order(["a", "a", "b"]) == ["a", "b"]
assert unique_in_order([]) == []
