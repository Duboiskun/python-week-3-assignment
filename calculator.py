def calculate_discount(price, discount_percent):
    if discount_percent >= 20:
        final = price * (1 - discount_percent / 100)
        return final
    else:
        return price

price = float(input("Enter Price: "))
discount_percent = float(input("Enter percentage discount: "))

print("Final Price:", calculate_discount(price, discount_percent))