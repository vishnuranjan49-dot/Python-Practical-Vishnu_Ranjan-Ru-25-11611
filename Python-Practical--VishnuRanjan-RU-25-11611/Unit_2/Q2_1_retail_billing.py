# Name:  Vishnu Ranjan
# Roll Number (ERP):  RU-25-11611
# Unit: 2 - Python Collections, Modules & Functions
# Question: 2.1 - Modular Retail Inventory & Billing System

import math
import datetime

import billing_utils as bu

# Inventory: code -> {name, price, stock, category}
inventory = {
    "P101": {"name": "Notebook", "price": 60.0, "stock": 100, "category": "Stationery"},
    "P102": {"name": "Pen Pack", "price": 120.0, "stock": 50, "category": "Stationery"},
    "P201": {"name": "Rice 5kg", "price": 450.0, "stock": 30, "category": "Grocery"},
    "P202": {"name": "Olive Oil", "price": 780.0, "stock": 15, "category": "Grocery"},
    "P301": {"name": "Headphones", "price": 1499.0, "stock": 10, "category": "Electronics"},
    "P302": {"name": "Power Bank", "price": 1999.0, "stock": 8, "category": "Electronics"},
}

# Categories currently on promotion (set)
promo_categories = {"Grocery", "Clothing", "Toys"}

cart = []                      # list of (code, qty)


def show_inventory():
    print(f"\n{'Code':<8}{'Name':<14}{'Category':<13}{'Price':>10}{'Stock':>8}")
    print("-" * 53)
    for code, item in inventory.items():
        print(f"{code:<8}{item['name']:<14}{item['category']:<13}"
              f"{item['price']:>10.2f}{item['stock']:>8}")


def add_to_cart():
    code = input("Enter product code: ").strip().upper()
    if code not in inventory:
        print("Invalid product code.")
        return
    try:
        qty = int(input("Enter quantity: "))
    except ValueError:
        print("Quantity must be a number.")
        return
    if qty <= 0:
        print("Quantity must be positive.")
        return
    if not bu.check_stock(inventory, code, qty):
        print("Not enough stock available.")
        return
    cart.append((code, qty))
    inventory[code]["stock"] -= qty
    print(f"Added {qty} x {inventory[code]['name']} to cart.")


def print_invoice():
    if not cart:
        print("Cart is empty.")
        return

    subtotal = 0.0
    purchased_categories = set()
    now = datetime.datetime.now()

    print("\n" + "=" * 58)
    print("                 RETAIL INVOICE")
    print("Date/Time:", now.strftime("%d-%m-%Y %H:%M:%S"))
    print("=" * 58)
    print(f"{'Item':<16}{'Qty':>5}{'Price':>12}{'Amount':>14}")
    print("-" * 58)
    for code, qty in cart:
        item = inventory[code]
        amount = item["price"] * qty
        subtotal += amount
        purchased_categories.add(item["category"])
        print(f"{item['name']:<16}{qty:>5}{item['price']:>12.2f}{amount:>14.2f}")

    discount_rate = bu.get_discount_rate(subtotal)
    discount = subtotal * discount_rate
    taxable = subtotal - discount
    gst = bu.calculate_gst(taxable)
    total = math.ceil(taxable + gst)      # round up to next rupee using math

    print("-" * 58)
    print(f"{'Subtotal':<36}{bu.format_money(subtotal):>22}")
    print(f"{'Discount (' + str(int(discount_rate * 100)) + '%)':<36}{'- ' + bu.format_money(discount):>22}")
    print(f"{'GST (18%)':<36}{bu.format_money(gst):>22}")
    print(f"{'GRAND TOTAL':<36}{bu.format_money(total):>22}")
    print("=" * 58)

    # Set operations
    print("Categories purchased        :", sorted(purchased_categories))
    print("Promotional categories      :", sorted(promo_categories))
    print("Purchased AND on promotion  :", sorted(purchased_categories & promo_categories))
    print("Purchased but NOT promo     :", sorted(purchased_categories - promo_categories))
    print("Promo categories not bought :", sorted(promo_categories - purchased_categories))
    print("All categories (union)      :", sorted(purchased_categories | promo_categories))
    if purchased_categories & promo_categories:
        print("Tip: promotional items were included in this purchase!")
    cart.clear()


def main():
    while True:
        print("\n===== RETAIL BILLING SYSTEM =====")
        print("1. Show inventory")
        print("2. Add item to cart")
        print("3. Generate invoice")
        print("4. Exit")
        choice = input("Choice: ").strip()
        if choice == "1":
            show_inventory()
        elif choice == "2":
            add_to_cart()
        elif choice == "3":
            print_invoice()
        elif choice == "4":
            print("Thank you!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
