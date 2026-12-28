import math

sales = [125000, 180000, 95000, 210000, 150000]

total_sales = sum(sales)
highest_sale = max(sales)
lowest_sale = min(sales)
average_sales = total_sales / len(sales)

profit = 45678.567
loss = -12500

print("FINANCIAL PERFORMANCE REPORT")
print("=" * 40)

print(f"Total sales:       ₦{total_sales:,.2f}")
print(f"Highest sale:      ₦{highest_sale:,.2f}")
print(f"Lowest sale:       ₦{lowest_sale:,.2f}")
print(f"Average sales:     ₦{average_sales:,.2f}")
print(f"Reported profit:   ₦{profit:,.2f}")
print(f"Absolute loss:     ₦{abs(loss):,.2f}")

print("=" * 40)

print(f"Square root of 144: {math.sqrt(144)}")
print(f"Ceiling of 8.3: {math.ceil(8.3)}")
print(f"Floor of 8.9: {math.floor(8.9)}")

print("=" * 40)
print(f"Profit margin example: {0.2567:.1%}")

