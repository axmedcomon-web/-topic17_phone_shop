# Full Name: Your Name Here

class Phone:
    def __init__(self, brand, model, price, stock):
        self.brand = brand
        self.model = model
        self.price = price
        self.stock = stock

p1 = Phone("Samsung", "A15", 18000, 5)
p2 = Phone("Tecno", "Spark 20", 14500, 8)
p3 = Phone("Infinix", "Hot 40", 16000, 0)

print(f"{p1.brand} - {p1.model} - {p1.price} - {p1.stock}")
print(f"{p2.brand} - {p2.model} - {p2.price} - {p2.stock}")
print(f"{p3.brand} - {p3.model} - {p3.price} - {p3.stock}")
print(type(p1))

p2.price = 13500
p1.stock = p1.stock - 2
print(p1.price, p1.stock)
print(p2.price, p2.stock)

class Broken:
    def __init__(self, name):
        name = name

b = Broken("test")
print(b.name)