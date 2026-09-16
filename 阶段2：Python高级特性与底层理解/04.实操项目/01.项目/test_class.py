class Wallet:
    def __init__(self, balance: float = 0) -> None:
        if balance < 0:
            raise ValueError("余额不能为负数")
        self._balance = balance

    @property
    def balance(self) -> float:
        return self._balance

    def deposit(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("存入金额必须为正数")
        self._balance += amount