def register(name: str, names: list[str] | None = None) -> list[str]:
    if names is None:
        names = []
    names.append(name)
    return names

first = register("小明")
second = register("小红")

assert first == ["小明"]
assert second == ["小红"]
assert first is not second
