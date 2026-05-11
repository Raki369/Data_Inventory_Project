# #Building Shopping Cart
# cart = []

# # Function to add item to cart
# def add_item(name, price, quantity):
#     item = (name, price, quantity)   # tuple packing
#     cart.append(item)

# # Function to display cart
# def show_cart():
#     print("\n Your Cart:")
#     print("-" * 30)
    
#     total = 0
    
#     for item in cart:
#         # tuple unpacking
#         name, price, quantity = item
        
#         item_total = price * quantity
#         total += item_total
        
#         print(f"{name} | Price: {price} | Qty: {quantity} | Total: {item_total}")
    
#     print("-" * 30)
#     print("Grand Total:", total)


# # Adding items
# add_item("Laptop", 50000, 1)
# add_item("Mouse", 500, 2)
# add_item("Keyboard", 1200, 1)

# # Display cart
# show_cart()

#CLI APP to add , remove ,total from cart

# cart = []

# # Add item
# def add_item():
#     name = input("Enter item name: ")
#     price = float(input("Enter price: "))
#     quantity = int(input("Enter quantity: "))

#     cart.append((name, price, quantity))  # tuple stored in list
#     print("✅ Item added successfully!\n")


# # Remove item
# def remove_item():
#     name = input("Enter item name to remove: ")

#     for item in cart:
#         if item[0] == name:
#             cart.remove(item)
#             print(" Item removed successfully!\n")
#             return

#     print("❌ Item not found!\n")


# # Show cart
# def show_cart():
#     if not cart:
#         print(" Cart is empty!\n")
#         return

#     print("\n Your Cart:")
#     print("-" * 40)

#     for name, price, quantity in cart:  # unpacking
#         print(f"{name} | Price: {price} | Qty: {quantity}")

#     print("-" * 40)


# # Total calculation
# def total_price():
#     total = 0

#     for name, price, quantity in cart:
#         total += price * quantity

#     print(f"\n Total Amount: {total}\n")


# # Main menu loop
# while True:
#     print("===== SHOPPING CART MENU =====")
#     print("1. Add Item")
#     print("2. Remove Item")
#     print("3. Show Cart")
#     print("4. Total Price")
#     print("5. Exit")

#     choice = input("Enter choice: ")

#     if choice == "1":
#         add_item()
#     elif choice == "2":
#         remove_item()
#     elif choice == "3":
#         show_cart()
#     elif choice == "4":
#         total_price()
#     elif choice == "5":
#         print("👋 Exiting... Bye!")
#         break
#     else:
#         print("❌ Invalid choice!\n")


#Word Frequency FInder using counter and duplicate finder using sets
from collections import Counter
# Input sentence
text = input("Enter a sentence: ")

# Normalize text (important for accuracy)
words = text.lower().split()

# 1️⃣ Word frequency using Counter
freq = Counter(words)

print("\n📊 Word Frequency:")
for word, count in freq.items():
    print(f"{word}: {count}")

# 2️⃣ Duplicate finder using sets
seen = set()
duplicates = set()

for word in words:
    if word in seen:
        duplicates.add(word)
    else:
        seen.add(word)

print("\n🔁 Duplicate Words:")
if duplicates:
    print(duplicates)
else:
    print("No duplicates found")