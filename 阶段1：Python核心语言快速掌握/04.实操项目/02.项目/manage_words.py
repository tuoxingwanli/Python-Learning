words = ["python", "linux", "python", "pytest", "linux", "python"]
counts: dict[str, int] = {}

for word in words:
    if word in counts:
        counts[word] += 1
    else:
        counts[word] = 1

for word in sorted(counts):
    print(f"{word}: {counts[word]}")

assert counts == {"python": 3, "linux": 2, "pytest": 1}
assert words == ["python", "linux", "python", "pytest", "linux", "python"]
