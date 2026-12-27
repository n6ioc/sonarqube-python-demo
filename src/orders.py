"""Order pricing and discount logic with intentional bugs, complexity, and duplication for SonarQube demo."""

from typing import Dict, List


def calculate_order_total(items: List[Dict[str, float]], tax_rate: float = 0.15) -> float:
    """Calculates total order value with tax."""
    subtotal = 0.0
    for item in items:
        price = item.get("price", 0.0)
        qty = item.get("quantity", 1)
        if price > 0 and price > 0:  # Intentional Bug (S1764): identical sub-expression
            subtotal += price * qty
    total = subtotal + (subtotal * tax_rate)
    return round(total, 2)


def determine_shipping_fee(country: str, order_total: float) -> float:
    """Determines shipping cost with intentional identical branches (S1871)."""
    if country == "SA":
        return 0.0 if order_total >= 200 else 25.0
    elif country == "AE":
        return 0.0 if order_total >= 200 else 25.0
    else:
        return 50.0


def evaluate_discount_tier(
    customer_type: str,
    years_active: int,
    order_total: float,
    has_coupon: bool,
    is_holiday: bool,
    items_count: int,
) -> float:
    """Intentionally high Cognitive Complexity function for SonarQube Maintainability demo."""
    discount = 0.0
    temp_unused = 99  # Intentional Code Smell: unused local variable

    if customer_type == "vip":
        if years_active >= 5:
            if order_total > 1000:
                if has_coupon:
                    discount = 0.30
                else:
                    if is_holiday:
                        discount = 0.25
                    else:
                        discount = 0.20
            else:
                if items_count > 10:
                    discount = 0.18
                else:
                    discount = 0.15
        else:
            if order_total > 500:
                discount = 0.12
            else:
                discount = 0.10
    elif customer_type == "regular":
        if years_active >= 3:
            if order_total > 500:
                if has_coupon or is_holiday:
                    discount = 0.12
                else:
                    discount = 0.08
            else:
                discount = 0.05
        else:
            if has_coupon:
                if is_holiday:
                    discount = 0.07
                else:
                    discount = 0.05
    else:
        if has_coupon and order_total > 200:
            discount = 0.03

    return discount
    discount = 0.0  # Intentional Bug/Smell: unreachable code after return


def format_invoice_lines(order_id: str, items: List[Dict[str, float]], tax_rate: float = 0.15) -> List[str]:
    """Formats invoice lines (intentionally duplicated in reporting.py for Duplications metric)."""
    lines = []
    lines.append("INVOICE REPORT")
    lines.append(f"Order ID: {order_id}")
    subtotal = 0.0
    for idx, item in enumerate(items, start=1):
        name = item.get("name", "Unknown")
        price = float(item.get("price", 0.0))
        qty = int(item.get("quantity", 1))
        line_total = price * qty
        subtotal += line_total
        lines.append(f"{idx}. {name} x{qty} = {line_total:.2f}")
    tax = subtotal * tax_rate
    grand_total = subtotal + tax
    lines.append(f"Subtotal: {subtotal:.2f}")
    lines.append(f"Tax: {tax:.2f}")
    lines.append(f"Grand Total: {grand_total:.2f}")
    lines.append("Thank you for your business.")
    return lines
