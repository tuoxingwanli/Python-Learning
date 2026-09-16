MEMBER_DISCOUNT_RATE = 0.10
COUPON_DISCOUNT_RATE = 0.20


def calculate_payable(
    unit_price: float,
    quantity: int,
    *,
    is_member: bool,
    coupon_code: str,
) -> tuple[float, float, float]:
    original_subtotal = unit_price * quantity
    member_discount = (
        original_subtotal * MEMBER_DISCOUNT_RATE
        if is_member
        else 0.0
    )
    coupon_discount = (
        original_subtotal * COUPON_DISCOUNT_RATE
        if coupon_code.strip().upper() == "PYTHON20"
        else 0.0
    )
    discount = max(member_discount, coupon_discount)
    final_subtotal = original_subtotal - discount
    return original_subtotal, discount, final_subtotal


original_subtotal, discount, final_subtotal = calculate_payable(
    79.5,
    2,
    is_member=True,
    coupon_code="PYTHON20",
)

print(f"原始小计：{original_subtotal:.2f}")
print(f"优惠：{discount:.2f}")
print(f"应付：{final_subtotal:.2f}")
