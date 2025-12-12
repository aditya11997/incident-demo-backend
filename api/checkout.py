"""
Checkout service placeholder with searchable markers.
"""


def process_payment(order):
    """
    Simulate a checkout flow with payment processing.
    """
    if not order.get("payment_method"):
        raise ValueError("checkout missing payment_method")
    # payment handling would go here
    return {"status": "paid", "order_id": order.get("id", "unknown")}

