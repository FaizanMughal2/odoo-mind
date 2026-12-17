---
title: SOP-03 Customer Return and Refund Policy
source_url: data/sops/sop03_returns_refunds.md
module: company_policy
license: FICTIONAL SAMPLE DATA written for the OdooMind demo. Acme Trading Pvt Ltd is not a real company.
---

# SOP-03 Customer Return and Refund Policy (Acme Trading Pvt Ltd)

> Sample data. This SOP belongs to a fictional company and exists only to demonstrate OdooMind.

**Owner:** Customer Service Manager. **Applies to:** Customer Service, Warehouse and Accounts Receivable. **Last reviewed:** 20 September 2026.

## Return window

- Customers may return goods within **14 calendar days** of delivery.
- Goods must be unused and in the original packaging, unless they are faulty.
- Faulty goods may be returned within **90 days** of delivery under warranty.
- Items sold as "clearance" and custom-cut materials cannot be returned unless faulty.

## Who approves a return

| Return value | Approver |
|---|---|
| Up to PKR 100,000 | Customer Service Officer |
| Above PKR 100,000 | Customer Service Manager |

## Procedure

1. The customer contacts Customer Service with the sales order number. The officer checks the delivery date and the return window.
2. If accepted, open the original **delivery order** in Odoo and click **Return**. Enter the quantities being returned. This creates a return receipt linked to the original sales order.
3. The warehouse receives the goods, inspects them within **2 working days** and writes the result in the chatter of the return receipt: "Resaleable", "Faulty" or "Damaged by customer".
4. Resaleable goods go back to stock (WH/Stock). Faulty goods go to the **WH/Quarantine** location for vendor claim. Goods damaged by the customer are sent back to the customer at their cost, and no refund is given.
5. After the return is validated, Accounts Receivable creates a **credit note** from the original customer invoice (never a new negative invoice).
6. Refunds are paid by bank transfer to the account the customer paid from, within **7 working days** of the credit note. Cash refunds are not allowed.

## Replacements

If the customer wants a replacement instead of a refund, Customer Service creates a new sales order at zero price that refers to the original order number in the **Customer Reference** field, and no credit note is issued.
