print("Welcome to Brew & Co Coffee!")

name = input("What is your name? ").strip()

menu = {
    "Black Coffee": 8,
    "Espresso": 6,
    "Latte": 5,
    "Tea": 3,
}

print("\nMenu:")
for drink, price in menu.items():
    print(f"{drink}: ${price}")

order = input("\nWhat would you like? ").strip().title()

if order not in menu:
    print("Sorry, we don't serve that.")
else:
    quantity = int(input("How many would you like? "))
    total = menu[order] * quantity
    print(f"\nThank you, {name}!")
    print(f"Your total is ${total}.")
