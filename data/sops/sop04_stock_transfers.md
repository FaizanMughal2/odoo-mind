---
title: SOP-04 Stock Transfer Rules Between Warehouses
source_url: data/sops/sop04_stock_transfers.md
module: company_policy
license: FICTIONAL SAMPLE DATA written for the OdooMind demo. Acme Trading Pvt Ltd is not a real company.
---

# SOP-04 Stock Transfer Rules Between Warehouses (Acme Trading Pvt Ltd)

> Sample data. This SOP belongs to a fictional company and exists only to demonstrate OdooMind.

**Owner:** Warehouse Manager. **Applies to:** all warehouse staff in Karachi (KHI), Lahore (LHE) and Islamabad (ISB). **Last reviewed:** 5 November 2026.

## Warehouses

Acme runs three warehouses in Odoo: **KHI** (main warehouse and import hub), **LHE** and **ISB** (regional warehouses). LHE and ISB are resupplied from KHI.

## Rules

1. Every movement of goods between warehouses must be recorded in Odoo **before** the truck leaves. No goods move on paper only.
2. Inter-warehouse transfers are requested by the regional warehouse supervisor and approved by the KHI Warehouse Manager.
3. Products tracked by **lot or serial number** must have the exact lots or serial numbers scanned on the transfer. Picking "any lot" is not allowed.
4. Removal strategy is **FEFO** (first expired, first out) for products with expiry dates and **FIFO** for everything else.
5. Transfers are validated by the receiving warehouse only after counting the goods. Differences above **1%** of the transferred quantity must be reported to the Warehouse Manager the same day.
6. Damaged goods found on arrival are moved to the receiving warehouse's Quarantine location, and a photo is posted in the chatter.

## Procedure

1. Regional supervisor creates an internal transfer request (or the replenishment report proposes one from reordering rules).
2. KHI Warehouse Manager approves by checking availability and clicking **Check Availability** to reserve stock.
3. KHI picker picks the goods, scans lots or serial numbers and validates the pick.
4. Driver takes the printed delivery slip. Odoo shows the goods in the transit location until they are received.
5. Receiving warehouse counts the goods and validates the receipt. Odoo then moves the goods into the regional stock location.

## Cut-off times

Transfer requests received before **2:00 PM** are dispatched the same day from KHI. Later requests are dispatched the next working day. Transfers are not dispatched on Sundays.
