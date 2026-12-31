import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from supply_chain_metrics import (  # noqa: E402
    batches_required,
    coverage_days,
    deviation_pct,
    expiry_capped_order,
    fill_rate,
    reorder_point,
    safety_stock,
    utilisation_pct,
)


def test_coverage_and_reorder_point():
    assert coverage_days(50, 10) == 5
    assert coverage_days(50, 0) is None
    assert reorder_point(10, 3, safety=5) == 35


def test_safety_stock():
    assert round(safety_stock(2, 4, z=1.0), 6) == 4


def test_expiry_cap_overrides_coverage():
    # Coverage need is 70, but only 40 can sell before expiry after stock.
    assert expiry_capped_order(10, 7, expected_stock=10, shelf_life_days=6) == 40


def test_rates_and_capacity():
    assert fill_rate(95, 100) == 0.95
    assert fill_rate(0, 0) is None
    assert deviation_pct(105, 100) == 5
    assert batches_required(101, 50) == 3
    assert utilisation_pct(120, 100) == 120
