---
title: SOP-10 Vendor Payment Runs and Customer Receipts
source_url: data/sops/sop10_payment_runs.md
module: company_policy
license: FICTIONAL SAMPLE DATA written for the OdooMind demo. Acme Trading Pvt Ltd is not a real company.
---

# SOP-10 Vendor Payment Runs and Customer Receipts (Acme Trading Pvt Ltd)

> Sample data. This SOP belongs to a fictional company and exists only to demonstrate OdooMind.

**Owner:** Finance Manager. **Applies to:** Accounts Payable and Accounts Receivable. **Last reviewed:** 15 November 2026.

## Vendor payment run

- Vendors are paid **once a week, every Thursday**. Urgent payments outside the run need CFO approval.
- Only **posted** vendor bills that are due on or before the following Wednesday are included.
- Payments are made by bank transfer only. Cheques are issued only to government bodies that require them.

### Procedure

1. On Wednesday, Accounts Payable filters vendor bills by due date and selects the bills to pay.
2. Click **Pay** to register a grouped payment per vendor (batch payment), using the main bank journal.
3. The Finance Manager reviews the batch payment list. Payment batches above **PKR 5,000,000** in total also need CFO sign-off.
4. The bank file is uploaded to the bank portal on Thursday morning. The person who uploads it must not be the person who created the payments.
5. When the bank statement is imported, the payments are reconciled with the bank transactions within **3 working days**.

## Customer receipts

1. Customer payments arrive by bank transfer. The bank statement is imported into Odoo daily.
2. Accounts Receivable reconciles each bank transaction with the matching open customer invoice. Use the invoice number in the payment reference to match.
3. Payments that cannot be matched within **5 working days** are posted to the suspense account and the salesperson is asked to identify the customer.
4. Partial payments are reconciled against the oldest invoice first, unless the customer specifies the invoice.

## Month-end

All bank accounts must be fully reconciled by the **3rd working day** of the following month.
