---
title: SOP-08 Inventory Counts and Stock Adjustments
source_url: data/sops/sop08_inventory_count.md
module: company_policy
license: FICTIONAL SAMPLE DATA written for the OdooMind demo. Acme Trading Pvt Ltd is not a real company.
---

# SOP-08 Inventory Counts and Stock Adjustments (Acme Trading Pvt Ltd)

> Sample data. This SOP belongs to a fictional company and exists only to demonstrate OdooMind.

**Owner:** Warehouse Manager, with Finance. **Applies to:** all warehouses. **Last reviewed:** 30 June 2026.

## Count schedule

- **Cycle counts:** fast-moving products (class A) are counted every **30 days**, class B every **90 days**, class C every **180 days**. The count frequency is set on each stock location in Odoo.
- **Full physical count:** once a year in the last week of June, before the financial year ends on 30 June. No goods move in or out during the full count.
- **Spot counts:** anytime the Warehouse Manager or Finance asks.

## Adjustment limits

| Difference value per product | Who may apply the adjustment |
|---|---|
| Up to PKR 20,000 | Warehouse Supervisor |
| PKR 20,001 to PKR 200,000 | Warehouse Manager |
| Above PKR 200,000 | Finance Manager, after a recount |

Every adjustment needs a reason selected or typed when the count is applied (for example "Damaged", "Counting error", "Theft suspected").

## Procedure

1. Open **Inventory > Operations > Physical Inventory** and filter by the location to count.
2. Counters enter the counted quantity for each product (scan the barcode where possible). Count blind: do not look at the on-hand quantity first.
3. Differences above the counter's limit are recounted by a second person.
4. The authorised person clicks **Apply** and enters the reason.
5. Scrapped goods are recorded as a **scrap order**, not as an adjustment.
