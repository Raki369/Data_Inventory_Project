import random

# =========================================
# STEP 1: CREATE CSV FILE WITH RANDOM DATA
# =========================================

products = [
    ("Laptop", "Electronics"),
    ("Mouse", "Electronics"),
    ("Keyboard", "Electronics"),
    ("Monitor", "Electronics"),
    ("Chair", "Furniture"),
    ("Table", "Furniture"),
    ("Sofa", "Furniture"),
    ("Notebook", "Stationery"),
    ("Pen", "Stationery"),
    ("Printer", "Electronics"),
    ("Bottle", "Kitchen"),
    ("Microwave", "Kitchen"),
    ("Fan", "Appliances"),
    ("AC", "Appliances"),
    ("Phone", "Electronics")
]

# Create CSV file
with open("inventory.csv", "w") as file:

    # Header
    file.write("product,category,price,quantity,total_price\n")

    # Random rows
    for product, category in products:

        price = random.randint(50, 50000)
        quantity = random.randint(1, 100)
        total_price=price*quantity #New column

        row = f"{product},{category},{price},{quantity},{total_price}\n"

        file.write(row)

print("inventory.csv created successfully!\n")


# =========================================
# STEP 2: READ CSV WITHOUT LIBRARIES
# =========================================

file = open("inventory.csv", "r")

lines = file.readlines()

file.close()


# =========================================
# STEP 3: CONVERT INTO STRUCTURED DATA
# =========================================

data = []

headers = lines[0].strip().split(",")

for line in lines[1:]:

    values = line.strip().split(",")

    record = {}

    for i in range(len(headers)):
        record[headers[i]] = values[i]

    data.append(record)

print("Structured Data:\n")
print(data)


# =========================================
# STEP 4: VALIDATE DATA TYPES
# =========================================

for item in data:
    item["price"] = int(item["price"])
    item["quantity"] = int(item["quantity"])

# =========================================
# STEP 5: ADDING TOTAL VALUES AT THE BOTTOM
# =========================================

total_price_sum=0
total_quantity_sum=0
total_price=0

for item in data:
    total_price_sum+=item['price'] * item['quantity']
    total_quantity_sum+=item["quantity"]
    total_price+=item['price']

with open('inventory.csv','a') as file :
    file.write(f"\n Total,,{total_price},{total_quantity_sum},{total_price_sum}\n")

# =========================================
# FEATURE 1: TOTAL INVENTORY VALUE
# =========================================

total_value = 0

for item in data:
    total_value += item["price"] * item["quantity"]

print("\nTotal Inventory Value:", total_value)


# =========================================
# FEATURE 2: CATEGORY-WISE VALUE
# =========================================

category_value = {}

for item in data:

    cat = item["category"]

    value = item["price"] * item["quantity"]

    category_value[cat] = category_value.get(cat, 0) + value

print("\nCategory-wise Value:")
print(category_value)


# =========================================
# FEATURE 3: MOST EXPENSIVE PRODUCT
# =========================================

max_item = data[0]

for item in data:

    if item["price"] > max_item["price"]:
        max_item = item

print("\nMost Expensive Product:")
print(max_item)


# =========================================
# FEATURE 4: LOW STOCK ALERT
# =========================================

print("\nLow Stock Products (<5):")

for item in data:

    if item["quantity"] < 5:
        print(item["product"], "-", item["quantity"])


# =========================================
# FEATURE 5: AVERAGE PRICE
# =========================================

total_price = 0

for item in data:
    total_price += item["price"]

avg = total_price / len(data)

print("\nAverage Product Price:", avg)





# =========================================
# FEATURE 6: SORT BY PRICE
# =========================================

sorted_data = sorted(
    data,
    key=lambda x: x["price"],
    reverse=True
)

print("\nProducts Sorted By Price:\n")

for item in sorted_data:
    print(item)

# =========================================
# FEATURE 7: SEARCH PRODUCT
# =========================================

name = input("\nEnter product name to search: ")

found = False

for item in data:

    if item["product"].lower() == name.lower():
        print("\nProduct Found:")
        print(item)
        found = True

if not found:
    print("Product not found!")