DEFAULT_TAX_RATE = 0.06

def calculate_total(prices: list[float], member_discount: bool = False) -> float:
    subtotal=sum(prices)
    if member_discount:
        subtotal *=0.9
    tax = subtotal*DEFAULT_TAX_RATE
    return subtotal+tax

prices = [79.0,
          35.5,
]

final_total = calculate_total(prices, member_discount=True)

print(f"应付：{final_total:.2f}")
