# SWYNEX Task 2 - Tiffin Center Order Classifier
# Model / API Integration Prototype

def ai_order_classifier(order_text):
    order_text = order_text.lower()
    items = []
    total = 0
    prices = {"idli": 30, "vada": 40, "dosa": 50, "poori": 40, "upma": 30}

    for item, price in prices.items():
        if item in order_text:
            import re
            match = re.search(r'(\d+)\s*' + item, order_text)
            qty = int(match.group(1)) if match else 1
            items.append(f"{qty} x {item} - Rs.{qty*price}")
            total += qty * price

    order_type = "Parcel" if "parcel" in order_text else "Dine-In"
    return items, total, order_type

print("=== Tiffin Center AI Classifier Demo ===")
orders = [
    "2 idli, 1 vada parcel",
    "1 dosa",
    "3 poori parcel, 2 upma"
]

for o in orders:
    items, total, otype = ai_order_classifier(o)
    print(f"\nInput: {o}")
    print(f"Items: {items}")
    print(f"Type: {otype} | Total Bill: Rs.{total}")
