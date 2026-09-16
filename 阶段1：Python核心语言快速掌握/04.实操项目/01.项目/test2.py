first = [1, 2]
second = [1, 2]
alias = first

print(first == second)  # True，值相同
print(first is second)  # False，不是同一个列表
print(first is alias)   # True，指向同一个列表

print("===============")
left = 10
right = 20
left, right = right, left
print(left, right)

print("===============")
first, *middle, last = [10, 20, 30, 40]
print(first)
print(middle)
print(last)
