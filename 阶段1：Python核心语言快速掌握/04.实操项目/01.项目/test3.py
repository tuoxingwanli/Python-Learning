a = [1, 2]
b = a
c = a.copy()
b.append(3)
c.append(4)

assert a == [1, 2, 3]
assert b == [1, 2, 3]
assert c == [1, 2, 4]
assert a is b
assert a is not c
assert b is not c