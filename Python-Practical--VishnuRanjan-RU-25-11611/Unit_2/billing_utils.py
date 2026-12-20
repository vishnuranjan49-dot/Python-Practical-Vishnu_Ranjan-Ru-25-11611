# Name: Vishnu Ranjan
# Roll Number (ERP):  RU-25-11611
# Unit: 2 - Python Collections, Modules & Functions
# Question: 2.1 - Helper module (billing_utils.py) used by Q2_1_retail_billing.py

GST_RATE = 0.18


def get_discount_rate(subtotal):
    """Tiered discount based on the cart subtotal."""
    if subtotal >= 5000:
        return 0.15
    elif subtotal >= 2000:
        return 0.10
    elif subtotal >= 1000:
        return 0.05
    return 0.0


def calculate_gst(amount):
    return amount * GST_RATE


def format_money(amount):
    return f"Rs. {amount:,.2f}"


def check_stock(inventory, code, qty):
    """Return True if the item exists and has enough stock."""
    return code in inventory and inventory[code]["stock"] >= qty
