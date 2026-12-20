# Billing Utility Module

def calculate_discount(total):
    if total >= 5000:
        discount = total * 0.20
    elif total >= 3000:
        discount = total * 0.10
    elif total >= 1000:
        discount = total * 0.05
    else:
        discount = 0

    return discount


def calculate_gst(amount):
    gst = amount * 0.18
    return gst


def generate_invoice(cart, inventory):

    total = 0
    categories = set()

    print("\n========== INVOICE ==========")

    for code, quantity in cart.items():

        item = inventory[code]

        price = item["price"] * quantity

        print(item["name"], "x", quantity, "=", price)

        total += price
        categories.add(item["category"])

    discount = calculate_discount(total)

    amount = total - discount

    gst = calculate_gst(amount)

    final_amount = amount + gst

    print("-----------------------------")
    print("Total Amount:", total)
    print("Discount:", discount)
    print("GST (18%):", gst)
    print("Final Amount:", final_amount)

    print("Purchased Categories:", categories)

    print("=============================")