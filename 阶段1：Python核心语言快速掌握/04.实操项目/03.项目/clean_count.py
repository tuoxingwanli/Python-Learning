values: list[object] = [10, None, -2, 20, "30", 0, 40]
total = 0
count = 0

for value in values:
    if value is None:
        continue
    if not isinstance(value, int) or isinstance(value, bool):
        continue
    if value < 0:
        continue
    if value == 0:
        break

    total += value
    count += 1

assert total == 30
assert count == 2
