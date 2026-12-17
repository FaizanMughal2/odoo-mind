---
title: SOP-02 Vendor Bill Approval Flow
source_url: data/sops/sop02_vendor_bill_approval.md
module: company_policy
license: FICTIONAL SAMPLE DATA written for the OdooMind demo. Acme Trading Pvt Ltd is not a real company.
---

# SOP-02 Vendor Bill Approval Flow (Acme Trading Pvt Ltd)

> Sample data. This SOP belongs to a fictional company and exists only to demonstrate OdooMind.

**Owner:** Finance Manager. **Applies to:** Accounts Payable team, purchasers and budget holders. **Last reviewed:** 15 October 2026.

## Purpose

To make sure Acme only pays for goods and services it ordered and received, at the agreed price, and that every vendor bill is approved by the right person before payment.

## Rules

1. **No PO, no pay.** Every vendor bill for goods must be linked to a confirmed purchase order (PO). Bills without a PO are returned to the vendor, except for utilities, rent and government fees.
2. **Three-way match.** Accounts Payable checks that the bill matches the PO (price and quantity) and the receipt (quantity actually received). The company uses the "Received quantities" bill control policy on all purchasable products, so a bill can only be created for what has been received.
3. Bills are entered within **2 working days** of arrival. Scanned PDF bills are uploaded to the Vendor Bills journal so that the bill is digitized and attached to the record.

## Approval levels

| Bill total (including tax) | Approver |
|---|---|
| Up to PKR 200,000 | Accounts Payable Officer |
| PKR 200,001 to PKR 1,000,000 | Finance Manager |
| Above PKR 1,000,000 | CFO |

Bills that do not match the PO by more than **2%** in price, or any quantity difference, must be approved by the purchaser who created the PO before Finance approval, whatever the amount.

## Procedure

1. Open the confirmed purchase order and create the bill from it, or upload the vendor's PDF and select the PO in the **Auto-Complete** field.
2. Check the vendor reference (vendor's invoice number), bill date, payment terms and taxes.
3. Attach the vendor's original document if it is not already attached.
4. If the amount is above your approval level, schedule an activity "Bill approval" for the approver. Do not confirm the bill yourself.
5. The approver checks the bill and clicks **Confirm** to post it.
6. Posted bills are paid in the weekly payment run (see SOP-10, Payment Runs).

## Not allowed

- Paying a bill that is still in draft.
- Changing the unit price on a bill to make it match the PO without an approved amended PO.
- Splitting a bill into several smaller bills to stay under an approval limit.
