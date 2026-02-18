all_prices = [25.00, 150.00, 10.00, 500.00, 45.00]

regular_total = 0
luxury_total = 0

for price in all_prices:
    if price < 100:
        regular_total += price
    else:
        luxury_total += price

print(f"Regular total: ${regular_total:.2f}")
print(f"Luxury total: ${luxury_total:.2f}")