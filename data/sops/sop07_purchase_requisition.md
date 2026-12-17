---
title: SOP-07 Purchase Requisition and Vendor Selection
source_url: data/sops/sop07_purchase_requisition.md
module: company_policy
license: FICTIONAL SAMPLE DATA written for the OdooMind demo. Acme Trading Pvt Ltd is not a real company.
---

# SOP-07 Purchase Requisition and Vendor Selection (Acme Trading Pvt Ltd)

> Sample data. This SOP belongs to a fictional company and exists only to demonstrate OdooMind.

**Owner:** Procurement Manager. **Applies to:** anyone who needs goods or services bought for the company. **Last reviewed:** 12 September 2026.

## Quotations needed

| Expected purchase value | Requirement |
|---|---|
| Up to PKR 150,000 | One quotation is enough |
| PKR 150,001 to PKR 1,500,000 | At least **3 RFQs** to different vendors, compared in Odoo |
| Above PKR 1,500,000 | Formal call for tenders, with at least 3 sealed offers, approved by the Procurement Committee |

## PO approval

- Purchase orders up to **PKR 500,000** are approved by the Procurement Manager.
- Purchase orders above PKR 500,000 need CFO approval. Odoo's purchase order approval setting is turned on with a minimum amount of PKR 500,000, so these orders stay in the "To Approve" state until a manager approves them.

## Procedure

1. The requester sends the request with item, quantity, needed-by date and budget code to procurement@acme-trading.example (fictional).
2. Procurement creates the RFQs in the Purchase app. For 3 or more quotes, the RFQs are linked as alternatives so prices can be compared side by side.
3. The best offer is chosen on price, lead time and vendor rating. The reason is written in the chatter if the cheapest offer is not chosen.
4. The chosen RFQ is confirmed into a purchase order. The other alternatives are cancelled.
5. The PO is sent to the vendor by email from Odoo.

## Approved vendors

Only vendors on the Approved Vendor List may be used. New vendors need a completed vendor registration form, NTN and bank details verified by Finance before the first PO.
