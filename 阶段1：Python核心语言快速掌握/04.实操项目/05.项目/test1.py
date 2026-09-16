numbers = [-5, -2, 0, 3, 6]

squares = [numbers**2 for number in numbers]
positive_square = [number**2 for number in numbers if number >0]
labels = [
    "正" if number > 0 else "零" if number == 0
    else "负" for number in numbers
]

assert squares == [25, 4, 0 ,9, 36]
assert positive_square == [9, 36]
assert labels == ["负", "负", "零", "正", "正"]

def classify_number(number: int) -> str:
    if number > 0:
        return "正"
    if number == 0:
        return "零"
    return "负"


labels = [classify_number(number) for number in numbers]
