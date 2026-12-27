"""Unit tests for the SonarQube Python demo project."""

from src.auth import find_user_in_memory, hash_password_weak, verify_default_admin
from src.orders import (
    calculate_order_total,
    determine_shipping_fee,
    evaluate_discount_tier,
    format_invoice_lines,
)
from src.reporting import format_summary_lines, summarize_revenue


def test_calculate_order_total():
    items = [
        {"name": "Keyboard", "price": 100.0, "quantity": 2},
        {"name": "Mouse", "price": 50.0, "quantity": 1},
    ]
    assert calculate_order_total(items, tax_rate=0.15) == 287.5


def test_determine_shipping_fee():
    assert determine_shipping_fee("SA", 250.0) == 0.0
    assert determine_shipping_fee("SA", 100.0) == 25.0
    assert determine_shipping_fee("US", 300.0) == 50.0


def test_evaluate_discount_tier_vip():
    discount = evaluate_discount_tier(
        customer_type="vip",
        years_active=6,
        order_total=1500.0,
        has_coupon=True,
        is_holiday=False,
        items_count=5,
    )
    assert discount == 0.30


def test_format_invoice_and_summary():
    items = [{"name": "Book", "price": 40.0, "quantity": 2}]
    invoice = format_invoice_lines("ORD-101", items)
    summary = format_summary_lines("ORD-101", items)
    assert invoice == summary
    assert any("Grand Total: 92.00" in line for line in invoice)


def test_summarize_revenue():
    stats = summarize_revenue([100.0, 200.0, 300.0])
    assert stats == {"count": 3, "total": 600.0, "average": 200.0}
    assert summarize_revenue([]) == {"count": 0, "total": 0.0, "average": 0.0}


def test_auth_helpers():
    assert len(hash_password_weak("test")) == 32
    assert verify_default_admin("admin", "SuperSecretPassword123!") is True
    assert verify_default_admin("admin", "wrong") is False
    rows = find_user_in_memory("ali")
    assert len(rows) == 1
