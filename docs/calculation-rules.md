# Calculation rules

## Sales rate
Use a weighted daily branch-item sales rate from 2026-10-01 to the last ended day, with recent days weighted more heavily. Decompose Free Product lines to the main item and Kit offers through their BOMs before calculating rates.

## Proposed branch order
Automatic quantity = sales rate × coverage days + variability safety − expected stock on arrival.

Coverage after arrival is tiered by branch-item daily rate:
- Fast, rate >= 1/day: 4 days
- Medium, 0.3 <= rate < 1/day: 5 days
- Slow, rate < 0.3/day: 7 days or one unit

## Expiry cap
Expected stock on arrival plus the proposed quantity must not exceed expected sales before expiry, keeping one safety day. The expiry cap overrides the one-unit minimum.

## Costing
Use the last actual supply/receipt price. Purchased items use their direct last-supply price. Manufactured items use recursive BOM component costs at each component's last-supply price. Items without a visible last supply remain unvalued and flagged; never silently substitute vendor list or standard cost.
