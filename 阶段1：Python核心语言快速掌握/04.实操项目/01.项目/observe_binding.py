def show(label: str, value: object) -> None:
    print(f"{label}: id={id(value)}, type={type(value).__name__}, value={value}")


numbers = [1, 2]
alias = numbers
shallow_copy = numbers.copy()

show("numbers", numbers)
show("alias", alias)
show("shallow_copy", shallow_copy)

numbers.append(3)

print("修改后：")
show("numbers", numbers)
show("alias", alias)
show("shallow_copy", shallow_copy)
