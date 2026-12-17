---
title: SOP-06 New Customer Onboarding and Credit Limits
source_url: data/sops/sop06_new_customer_credit.md
module: company_policy
license: FICTIONAL SAMPLE DATA written for the OdooMind demo. Acme Trading Pvt Ltd is not a real company.
---

# SOP-06 New Customer Onboarding and Credit Limits (Acme Trading Pvt Ltd)

> Sample data. This SOP belongs to a fictional company and exists only to demonstrate OdooMind.

**Owner:** Credit Controller. **Applies to:** Sales and Accounts Receivable. **Last reviewed:** 10 October 2026.

## Creating a customer

1. Search Odoo Contacts before creating a new customer to avoid duplicates. Search by company name, phone number and NTN (National Tax Number).
2. Create the customer as a **Company** contact, with individual buyers as child contacts.
3. Mandatory fields: legal name, address, NTN, phone, email for invoices, and the salesperson.
4. New customers start on **advance payment** (100% before delivery) for their first 3 orders.

## Credit limits

After 3 orders paid on time, the salesperson may request credit terms by emailing the Credit Controller with the last 3 invoices.

| Credit limit | Approver | Maximum payment terms |
|---|---|---|
| Up to PKR 1,000,000 | Credit Controller | 30 days |
| PKR 1,000,001 to PKR 5,000,000 | Finance Manager | 45 days |
| Above PKR 5,000,000 | CFO | 60 days |

The approved limit is entered in the customer's **Credit Limit** field in the Accounting tab, and the payment terms are set on the customer so they are used on every quotation.

## Overdue accounts

- Customers with invoices overdue by more than **15 days** are put on hold: no new sales orders are confirmed until the overdue amount is paid.
- Payment follow-up reminders are sent automatically at 7, 15 and 30 days overdue.
- After 60 days overdue, the account is handed to the Finance Manager for recovery.
