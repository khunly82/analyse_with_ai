from app.services.pricing_service import compute_totals, percent_of


def test_totals_without_discount():
    totals = compute_totals([1000, 500], discount_percent=0, vat_rate_percent=21)

    assert totals.subtotal_cents == 1500
    assert totals.discount_cents == 0
    assert totals.vat_cents == 315
    assert totals.total_cents == 1815


def test_totals_of_empty_order_is_zero():
    totals = compute_totals([], discount_percent=0, vat_rate_percent=21)

    assert totals.total_cents == 0


def test_percent_of_rounds_to_nearest_cent():
    assert percent_of(1050, 21) == 221
    assert percent_of(10, 21) == 2
