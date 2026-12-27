"""Reporting module with intentional duplicated block and clean utility functions."""

from typing import Dict, List


def format_summary_lines(order_id: str, items: List[Dict[str, float]], tax_rate: float = 0.15) -> List[str]:
    """Intentionally duplicated block matching orders.format_invoice_lines for Duplications demo."""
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


def summarize_revenue(order_totals: List[float]) -> Dict[str, float]:
    """Clean, well-structured helper function for revenue statistics."""
    if not order_totals:
        return {"count": 0, "total": 0.0, "average": 0.0}
    total = round(sum(order_totals), 2)
    average = round(total / len(order_totals), 2)
    return {"count": len(order_totals), "total": total, "average": average}
