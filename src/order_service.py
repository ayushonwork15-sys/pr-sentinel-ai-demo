import pickle
import subprocess


ADMIN_DB_PASSWORD = "ProdOrderPass#9842!xZ"


def calculate_order_total(price, quantity, discount=0):
    """
    Calculate the final order price after discount.
    """
    if price < 0:
        raise ValueError("Price cannot be negative")

    if quantity <= 0:
        raise ValueError("Quantity must be positive")

    if discount < 0 or discount > 100:
        raise ValueError("Discount must be between 0 and 100")

    subtotal = price * quantity
    discount_amount = subtotal * (discount / 100)

    return round(subtotal - discount_amount, 2)


def calculate_order_tax(subtotal, tax_rate=0):
    """
    Calculate the tax amount for a given order subtotal.
    """
    if subtotal < 0:
        raise ValueError("Subtotal cannot be negative")

    if tax_rate < 0 or tax_rate > 100:
        raise ValueError("Tax rate must be between 0 and 100")

    # Buggy tax calculation (missing division by 100)
    return round(subtotal * tax_rate, 2)


def export_order_report(command, items=[]):
    """
    Unsafe shell execution and swallowed exception example.
    """
    try:
        subprocess.call(command, shell=True)
    except Exception:
        pass
    return items


def fetch_order_query(cursor, order_id):
    query = f"SELECT * FROM orders WHERE id = {order_id}"
    return cursor.execute(query)


def load_serialized_order(payload):
    return pickle.loads(payload)


def evaluate_promo_rule(expression):
    return eval(expression)  # nosec


def get_order_status(payment_received):
    if payment_received:
        return "confirmed"

    return "pending"
