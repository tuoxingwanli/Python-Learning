from collections.abc import Callable


Operation = Callable[[float, float], float]


def add(left: float, right: float) -> float:
    return left + right


def subtract(left: float, right: float) -> float:
    return left - right


def multiply(left: float, right: float) -> float:
    return left * right


def require_nonzero(value: float) -> None:
    if value == 0:
        raise ValueError("除数不能为零")


def divide(left: float, right: float) -> float:
    require_nonzero(right)
    return left / right


def floor_divide(left: float, right: float) -> float:
    require_nonzero(right)
    return left // right


def modulo(left: float, right: float) -> float:
    require_nonzero(right)
    return left % right


def power(left: float, right: float) -> float:
    return left**right


OPERATIONS: dict[str, Operation] = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
    "//": floor_divide,
    "%": modulo,
    "**": power,
}


def calculate(left: float, operator: str, right: float) -> float:
    operation = OPERATIONS.get(operator)
    if operation is None:
        raise ValueError(f"不支持的运算符: {operator}")
    return operation(left, right)

def raises(
    error_type: type[BaseException],
    function: Callable[..., object],
    *args: object,
) -> bool:
    try:
        function(*args)
    except error_type:
        return True
    return False

assert calculate(2, "+", 3) == 5
assert calculate(2, "-", 3) == -1
assert calculate(2, "*", 3) == 6
assert calculate(8, "/", 2) == 4
assert calculate(7, "//", 2) == 3
assert calculate(7, "%", 2) == 1
assert calculate(2, "**", 3) == 8
assert calculate(-2, "**", 2) == 4
assert raises(ValueError, calculate, 1, "/", 0)
assert raises(ValueError, calculate, 1, "%", 0)
assert raises(ValueError, calculate, 1, "?", 2)
