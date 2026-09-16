def add(left: float, right: float) -> float:
    return left + right

def subtract(left: float, right: float) -> float:
    return left - right

def multiply(left: float, right: float) -> float:
    return left * right

def divide(left: float , right: float) -> float:
    if right == 0:
        raise ValueError("除数不能为零")
    return left / right

OPERATIONS = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide
}

def calculate(left: float, operator: str, right: float) -> float:
    operation = OPERATIONS.get(operator)
    if operation is None:
        raise ValueError(f"不支持的运算符：{operator}")
    return operation(left, right)

def parse_number(raw: str) -> float:
    try:
        return float(raw)
    except ValueError as error:
        raise ValueError(f"不是有效数字: {raw}") from error
