# Supply-chain analyses

Generic analysis catalogue for demand, inventory, production, purchasing, warehousing, distribution, quality, and cost control. This document contains methods and definitions only. Operational data, company records, credentials, exports, and spreadsheets must stay outside this repository.

## 1. Demand and sales-rate analysis

- Daily demand by location, channel, category, and item.
- Weighted sales rate with recent days weighted more heavily.
- Forecast comparison with rolling-origin backtests; report WAPE, bias, and MAE.
- Intermittent-demand models such as ADIDA, TSB, and Croston variants, adopted by demand class only after shadow evaluation.
- Offer, bundle, and free-product decomposition before rate calculation so component demand is not lost or double-counted.
- Weekday, seasonality, promotion, price-change, and new-location ramp effects, entered as explicit assumptions rather than hidden adjustments.

## 2. Inventory and replenishment analysis

- ABC classification by consumption value and XYZ classification by demand variability.
- Coverage days, turnover, minimum stock, maximum stock, safety stock, and reorder point.
- Expected stock on arrival after forecast consumption during lead time.
- Tiered coverage by demand speed, constrained by shelf life.
- Expiry cap: expected stock plus the proposed order must not exceed expected sales before expiry, with a safety margin.
- FEFO readiness, lot age, near-expiry quantity, expired quantity, and returns.
- Stagnant and dead stock by age, value, location, and last movement.
- Inventory accuracy from cycle counts and physical stocktakes; adjustments separated into count differences, damage, expiry, and accumulated consumption.

## 3. Production planning analysis

- Net production requirement after usable finished-goods stock, work in progress, confirmed inbound supply, and branch or warehouse balances.
- Recursive bill-of-materials explosion to raw materials, packaging, wrapping, and intermediate products.
- Explicit production-waste allowance applied only where the process creates waste.
- Hall, line, and work-centre load versus demonstrated capacity.
- Batch size, setup and changeover time, run time, planned downtime, availability, performance, quality, and overall equipment effectiveness.
- Labour analysis using direct hands-on labour only; supervision, quality sampling, engineering, and maintenance are separate constraints unless a person works on the batch full time.
- Yield, scrap, rework, manual consumption, and recorded-versus-measured consumption quality.
- Required-versus-actual production, deviation percentage, cause, owner, and corrective action.

## 4. Purchasing and supplier analysis

- Net purchasing requirement after usable stock and confirmed open orders; unconfirmed orders do not count as coverage.
- Last actual supply or receipt price for valuation; missing prices remain unvalued and flagged rather than replaced silently.
- Supplier lead time: quoted, uploaded, and actual; lead-time variability and late-order ageing.
- Minimum order quantity, pack size, rounding, and order consolidation.
- Supplier price movement, single-source risk, quality rejections, returns, and delivery reliability.
- Open purchase orders by status: required, ordered, received, remaining, expected date, and price variance.
- Purchasing cash-flow timing from expected receipts and payment terms.
- Direct-to-location supply separated from central-warehouse supply.

## 5. Warehouse and distribution analysis

- Stock by warehouse and location, with damaged, quality-hold, expired, and stagnant stock excluded from usable coverage.
- Fill rate, order completeness, picking accuracy, dispatch lead time, and on-time delivery.
- Transfer suggestions from surplus to shortage locations before new production or purchasing.
- In-transit stock and confirmed inbound supply, separated from unconfirmed plans.
- Frozen capital in inventory and coverage value by category.
- Branch order adherence: proposed quantity, confirmed quantity, delivered quantity, and deviation reason.

## 6. Quality, waste, and expiry analysis

- Scrap and damaged stock by item, location, cause, quantity, and value.
- Returns as a percentage of sales and the price needed to cover expected returns where relevant.
- Shelf-life compliance, near-expiry alerts, FEFO exceptions, and expired-stock write-offs.
- Production waste versus standard, inventory-adjustment waves, and measurement-quality checks.
- Data-quality gates for unmapped locations, duplicate codes, missing bills of materials, missing prices, negative stock, and unexplained zero values.

## 7. Cost and profitability analysis

- Purchased-item cost from the last actual supply price.
- Manufactured-item cost from recursive bill-of-materials components, each valued at its own last actual supply price.
- Cost coverage: the share of sales value with a complete, visible cost basis.
- Margin by item, category, channel, location, offer, and customer segment where data permissions allow.
- Loss-making offers and bulk-price exceptions flagged for a pricing decision, not hidden inside averages.
- Inventory valuation anomalies, including residual value with little or no quantity, investigated through valuation layers by the accountable finance team.

## 8. Control rhythm

- Daily: sales versus target, top deviations, shortages, near-expiry stock, production required versus actual, urgent purchases, and data-quality exceptions.
- Weekly: forecast accuracy, supplier delivery, warehouse fill rate, stagnant stock, scrap, returns, and corrective actions.
- Monthly: plan-versus-actual production and purchasing, inventory accuracy, capacity, profitability, supplier scorecards, and assumption review.
- Every deviation needs a definition, threshold, owner, cause, action, and due date. A missing value is shown as unavailable with a reason; a real zero remains zero.
