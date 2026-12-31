"""Generic supply-chain planning metrics.

No operational data is included in this repository. Inputs are plain numbers
supplied by the caller from an approved source system.
"""

from math import ceil, sqrt


def coverage_days(stock: float, daily_rate: float) -> float | None:
    """Days of stock at the current daily rate; None when demand is zero."""
    if daily_rate <= 0:
        return None
    return max(stock, 0.0) / daily_rate


def safety_stock(daily_sd: float, lead_time_days: float, z: float = 1.28) -> float:
    """Demand-variability safety stock for a fixed lead time."""
    if daily_sd < 0 or lead_time_days < 0:
        raise ValueError("daily_sd and lead_time_days must be non-negative")
    return z * daily_sd * sqrt(lead_time_days)


def reorder_point(daily_rate: float, lead_time_days: float, safety: float = 0.0) -> float:
    """Stock level at which replenishment should be triggered."""
    return max(daily_rate, 0.0) * max(lead_time_days, 0.0) + max(safety, 0.0)


def expiry_capped_order(
    daily_rate: float,
    coverage: float,
    expected_stock: float,
    shelf_life_days: float,
    safety_margin_days: float = 1.0,
    variability_safety: float = 0.0,
) -> float:
    """Proposed order quantity with a hard shelf-life cap.

    The cap overrides coverage and variability safety so expected stock plus
    the order does not exceed expected sales before expiry.
    """
    need = daily_rate * coverage + variability_safety - expected_stock
    sellable_days = max(shelf_life_days - safety_margin_days, 0.0)
    cap = daily_rate * sellable_days - expected_stock
    return max(min(need, cap), 0.0)


def fill_rate(delivered: float, ordered: float) -> float | None:
    """Delivered share of ordered quantity; None when nothing was ordered."""
    if ordered <= 0:
        return None
    return delivered / ordered


def deviation_pct(actual: float, plan: float) -> float | None:
    """Signed plan deviation percentage; None when the plan is zero."""
    if plan == 0:
        return None
    return 100.0 * (actual - plan) / plan


def batches_required(quantity: float, batch_size: float) -> int:
    """Whole batches needed for a quantity."""
    if batch_size <= 0:
        raise ValueError("batch_size must be positive")
    if quantity <= 0:
        return 0
    return ceil(quantity / batch_size)


def utilisation_pct(load_hours: float, usable_hours: float) -> float | None:
    """Capacity utilisation percentage; None when usable hours are zero."""
    if usable_hours <= 0:
        return None
    return 100.0 * load_hours / usable_hours
