total = 120
discount = 0.20

if total > 100:
    total_after_discount = total * (1 - discount)
    print(f"Total: ${total_after_discount:.2f} (20% discount applied)")
else:
    print(f"Total: ${total:.2f}")
