# Planning by Omar Khattab

Controlled public repository for planning-system methods, calculation rules, and generic code. Anyone may read, review, and propose changes through a pull request. Direct changes to the main branch are not accepted; the owner reviews and approves merges.

## Scope
- Demand and sales-rate calculations
- Branch proposed-order logic
- Inventory coverage and expiry controls
- Production, materials, and purchasing planning logic
- Supply-chain analyses across warehousing, distribution, quality, waste, capacity, suppliers, and profitability
- Odoo and Google Sheets integration code

## Data policy
Do not commit company data, customer or employee data, credentials, API keys, tokens, exports, or operational spreadsheets. Keep secrets in approved secure storage and operational data in its source systems. Examples must use generic or clearly hypothetical numbers.

## Structure
- `docs/` — calculation rules, planning-system analyses, supply-chain analysis catalogue, and design notes
- `src/` — application and calculation code
- `tests/` — automated checks

## Contribution control
- Open an issue or pull request for review.
- Keep each pull request focused and explain the method, assumptions, and tests.
- Do not include operational data or secrets in issues, comments, commits, or attachments.
