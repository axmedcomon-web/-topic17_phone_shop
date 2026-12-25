# Full Name: Your Name Here

class Phone:
    def __init__(self, brand, model, price, stock):
        self.brand = brand
        self.model = model
        self.price = price
        self.stock = stock

phones = [
    Phone("Samsung", "A15", 18000, 5),
    Phone("Tecno", "Spark 20", 14500, 8),
    Phone("Infinix", "Hot 40", 16000, 0),
    Phone("Samsung", "A05", 12000, 3),
    Phone("Tecno", "Pop 8", 9500, 10),
    Phone("Nokia", "C32", 11000, 2),
]

def stock_value(phone):
    return phone.price * phone.stock

def sell(phone, quantity):
    if quantity <= 0:
        return "Quantity must be at least 1"
    if quantity > phone.stock:
        return f"Only {phone.stock} {phone.model} left"
    phone.stock -= quantity
    return f"Sold {quantity} {phone.model}. Paid {quantity * phone.price:,}. Left: {phone.stock}"

def find_phone(model):
    target = model.strip().lower()
    for phone in phones:
        if phone.model.strip().lower() == target:
            return phone
    return None

for i, phone in enumerate(phones, start=1):
    if phone.stock == 0:
        print(f"{i}. {phone.brand} {phone.model}: {phone.price:,} (OUT OF STOCK)")
    else:
        print(f"{i}. {phone.brand} {phone.model}: {phone.price:,} ({phone.stock} in stock)")

total = 0
for phone in phones:
    total += stock_value(phone)
print(f"Total stock value: {total:,}")

cheapest = phones[0]
for phone in phones:
    if phone.price < cheapest.price:
        cheapest = phone
print(f"Cheapest: {cheapest.brand} {cheapest.model} {cheapest.price}")

brand_stock = {}
for phone in phones:
    brand_stock[phone.brand] = brand_stock.get(phone.brand, 0) + phone.stock
print(brand_stock)

low_stock = [phone.model for phone in phones if phone.stock < 3]
print(f"Low stock: {low_stock}")

print(sell(phones[1], 3))
print(sell(phones[2], 1))
print(sell(phones[0], 0))
print(sell(phones[5], 2))

for query in ["pop 8", " a15 ", "iPhone 15"]:
    found = find_phone(query)
    if found:
        print(f"{found.brand} {found.model} costs {found.price:,}")
    else:
        print(f"{query} not found")

total = 0
for phone in phones:
    total += stock_value(phone)
print(f"New total stock value: {total:,}")

assert stock_value(Phone("Test", "X", 1000, 3)) == 3000
assert sell(Phone("Test", "Y", 500, 1), 5) == "Only 1 Y left"
print("All tests passed")