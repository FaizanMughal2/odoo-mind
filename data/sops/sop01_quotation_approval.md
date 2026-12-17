---
title: SOP-01 Quotation Approval Limits
source_url: data/sops/sop01_quotation_approval.md
module: company_policy
license: FICTIONAL SAMPLE DATA written for the OdooMind demo. Acme Trading Pvt Ltd is not a real company.
---

# SOP-01 Quotation Approval Limits (Acme Trading Pvt Ltd)

> Sample data. This SOP belongs to a fictional company and exists only to demonstrate OdooMind.

**Owner:** Head of Sales. **Applies to:** all sales staff who create quotations in the Odoo Sales app. **Last reviewed:** 1 November 2026.

## Purpose

To make sure every quotation sent to a customer has a price and discount that the company has approved, and that large deals are reviewed by management before the customer sees them.

## Approval limits

| Quotation total (before tax) | Who may approve and send it |
|---|---|
| Up to PKR 500,000 | The salesperson who created it |
| PKR 500,001 to PKR 2,500,000 | Sales Team Leader |
| PKR 2,500,001 to PKR 10,000,000 | Head of Sales |
| Above PKR 10,000,000 | Head of Sales and the Chief Financial Officer (CFO) |

## Discount limits

- A salesperson may give a discount of up to **5%** on any order line without approval.
- Discounts from 5.01% to **15%** need Sales Team Leader approval.
- Discounts above **15%** need Head of Sales approval, whatever the order total.
- Discounts are entered in the **Disc.%** column of the order line, never by lowering the unit price by hand.

## Procedure

1. Create the quotation in the Sales app and select the customer, the pricelist and the payment terms agreed in the customer master data.
2. Use the approved quotation template "Acme Standard Terms" so that the validity period (15 days) and terms and conditions are filled in automatically.
3. If the total or a discount is above your limit, do not click **Send**. Instead, schedule a **To-Do activity** on the quotation for your approver with the subject "Approval needed" and a one-line reason.
4. The approver reviews the margin (the Margin field must be visible on the quotation) and either replies in the chatter with "Approved" or explains the required change.
5. After approval, send the quotation by email from Odoo so the communication is logged in the chatter.
6. Never confirm a quotation into a sales order before the customer has accepted it in writing or signed it online.

## Exceptions

Tender and government quotations always need Head of Sales approval, regardless of amount. Quotations below PKR 50,000 to existing customers with no discount may be sent without a template.

## Contact

Questions about this SOP: sales.ops@acme-trading.example (fictional address).
