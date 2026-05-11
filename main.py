products = [
    {"name": "Telefon", "price": 250},
    {"name": "Notebook", "price": 900},
    {"name": "Mouse", "price": 40},
    {"name": "Keyboard", "price": 70},
    {"name": "Monitor", "price": 300}
]

expensive = []
cheap = []

for product in products:
    if product["price"] >= 200:
        expensive.append(product["name"])
    else:
        cheap.append(product["name"])

print("Qimmat mahsulotlar:")
for item in expensive:
    print(item)

print("Arzon mahsulotlar:")
for item in cheap:
    print(item)

total = 0

for product in products:
    total += product["price"]

print("Umumiy narx:", total)
