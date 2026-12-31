price = float(input("Enter price: "))
discount = float(input("Enter discount: "))
mem = input("Member Status (true/false): ").strip().lower() in ("true", "yes", "y", "1")


def cal(price, discount, member):
    if price < 0:
        return "Invalid price"

    if discount < 0:
        return "Invalid discount"

    if discount > 50:
        return "Discount cannot exceed 50%"

    fp = price - (price * discount) / 100
    if member:
        fp -= (fp * 5) / 100
    return fp


x = cal(price, discount, mem)
print("Final price: ", x)