MEMBER_DISCOUNT_RATE = 0.10

product_name = input("商品名：").strip()
unit_price = float(input("单价："))
quantity = int(input("数量："))
raw_member = input("是否会员[yes/no]:").strip().casefold()

is_member = raw_member in {"yes", "y"}
subtotal = unit_price * quantity
discount = subtotal * MEMBER_DISCOUNT_RATE if is_member else 0.0
payable = subtotal - discount

print("-" * 24)
print(f"商品：{product_name}")
print(f"单价：{unit_price:.2f}")
print(f"数量：{quantity}")
print(f"优惠：{discount:.2f}")
print(f"应付：{payable:.2f}")