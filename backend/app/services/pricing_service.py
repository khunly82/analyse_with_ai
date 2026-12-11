from dataclasses import dataclass


@dataclass(frozen=True)
class Totals:
    subtotal_cents: int
    discount_cents: int
    vat_cents: int
    total_cents: int


def percent_of(amount_cents: int, percent: int) -> int:
    """Pourcentage d'un montant en centimes, arrondi au centime le plus proche."""
    return (amount_cents * percent + 50) // 100


def compute_totals(line_totals: list[int], discount_percent: int, vat_rate_percent: int) -> Totals:
    subtotal = sum(line_totals)
    discount = subtotal * discount_percent // 100
    vat = percent_of(subtotal, vat_rate_percent)
    total = subtotal - discount + vat
    return Totals(
        subtotal_cents=subtotal,
        discount_cents=discount,
        vat_cents=vat,
        total_cents=total,
    )
