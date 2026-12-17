---
title: Vendor bills
source_url: https://www.odoo.com/documentation/20.0/applications/finance/accounting/vendor_bills.html
module: accounting
license: CC BY-SA 4.0, (c) Odoo S.A. Source: https://github.com/odoo/documentation
---

# Vendor bills

Vendor bills can be registered either **manually** or **automatically** in Odoo. The
Aged Payable report provides an overview of all
outstanding bills to help ensure timely payment of the correct amounts.

**See also:**
  - Tutorial [Registering a vendor bill](https://www.odoo.com/slides/slide/register-a-vendor-bill-6582)
  - Manage
  - Credit notes

## Bill creation

### Manually

To create a vendor bill manually, go to **Accounting > Vendors > Bills** and
click **New**.

**Tip:**
Alternatively, it is possible to create a vendor bill from the Accounting dashboard:

  - either click **New** on the **Purchases** journal;
  - or click the **(vertical ellipsis)** icon of the
**Purchases** journal, then **Bill** under the **New** section.

### Automatically

Vendor bills can be automatically created by sending an email to an email alias associated with the purchase journal, or by
uploading a PDF.

**Note:**
  - Once the bill is uploaded, the PDF document appears on the right side of the screen, making it
easy to fill in the bill information.
  - Bills can be digitized for automatic
completion and matched with purchase orders to replace OCR-detected data with the
existing purchase order's details.
  - Services such as digitizing scanned or PDF vendor bills in Odoo require In-App Purchase (IAP) credits.

To automatically post bills from selected vendors, go to **Accounting > Vendors > Vendors** and select the relevant vendor. In the **Accounting** tab, under the
**General** section, update the **Auto-post bills** field  with one of the following
options:

- **Always**
- **Ask after 3 validations without edits**
- **Never**

**See also:**
Document digitization

## Bill completion

Whether the bill is created manually or automatically, make sure the following fields are
appropriately completed:

- **Vendor**: Odoo automatically fills in some information based on the information on the
vendor's contact record as well as previous purchase orders and bills.
- **Bill Reference**: Add the sales order reference provided by the vendor. This field is
used to match the products when they are received.
- **Auto-Complete**: Select a past bill/purchase order to complete the document
automatically. The **Vendor** field should be completed before completing this field.
- **Bill Date**: Select the document's issuance date.
- **Accounting Date**: Update the document's accounting registration date if needed.
- **Payment Reference**: The **Memo** field automatically includes the payment
reference once the payment is registered.
- **Recipient Bank**: Indicates the account number to which the payment will be made. This
field is required when paying via batch payment files (such as NACHA and SEPA Direct Debit).
- **Due Date** or **Payment Terms** must be specified for the bill payment.
- **Journal**: Select which journal should record the bill and in which currency.

In the **Invoice Lines** tab:

- To access the product catalog, click Catalog.
- Select the products and quantities, then click **Back to Bill** to return to the vendor
bill; the selected catalog items will appear in the vendor bill lines.
- Update the **Quantity**, **Price**, and Taxes fields if needed.

**Tip:**
If the bill line does not correspond to an existing product in the database, click **Add a line** and enter a description for the bill line without linking it to a product.

**Note:**
Multiple bills for the same purchase order may be issued if the vendor is on back-order and sends
invoices as products are shipped or if the vendor sends partial bills or requests a deposit. In
this case, multiple bills may have the same **Bill Reference**.

## Purchase order matching

Matching a purchase order (PO) with a vendor bill verifies that billed quantities and prices align
with the original order, ensuring payment accuracy.

**Tip:**
To display the **Purchase Order** column in a vendor bill, click the
**(adjust settings)** icon and enable **Purchase Order**.

### Matching to an existing PO

If a purchase order exists for the created vendor bill,
use one of the following methods:

- To automatically fill in the bill lines using all lines from the selected purchase order, click
the **Auto-Complete** field and select the relevant purchase order:

- A smart button displaying the purchase order number appears at the top of the vendor bill.
- All bill lines are automatically populated to reflect the matched purchase order.
- The corresponding purchase order number appears in the **Purchase Order** column of
the vendor bill.

- To match a vendor bill with specific purchase order lines, follow these steps:

1. Click the **PO Matching** smart button to access the **Purchase Matching** list
view, which displays all purchase order lines linked to the vendor on the bill.

**Note:**
Only received products from purchase order lines appear in the **Purchase matching**
list view.

1. Select the relevant purchase order lines and the draft vendor bill (shown in grey).

**Tip:**
If needed, update the **Quantity** and **Price** in the purchase order
lines. This will also update the corresponding purchase order.

1. Click **Match**.

Back in the vendor bill:

- The **PO Matching** smart button displays the matching percentage with the corresponding
purchase order.
- A smart button displaying the purchase order number appears at the top of the vendor bill.
- The bill lines are updated to reflect the matched purchase order lines.
- The corresponding purchase order number appears in the **Purchase Order** column of the
vendor bill.

**Note:**
If quantities or prices on the vendor bill differ from the purchase order, these changes are
highlighted in the **Purchase Order** column:

  - An **(exclamation triangle)** icon indicates a change
in quantity.
  - A downward arrow appears if the vendor bill price is lower than the purchase order price, while
an upward arrow indicates a higher price.

### Processing without a pre-existing PO

If no purchase order exists for the vendor bill, follow these steps:

1. Once the vendor bill is created and completed, click the **PO Matching** smart button.
1. Select the draft vendor bill from the list (shown in grey), and click **Add to PO**.
1. In the **Add to Purchase Order** window, click **Add Products** to create a new
purchase order directly from the vendor bill lines.
1. In the new purchase order, click **Receive**, then **Validate**.
1. Use the breadcrumbs to return to the new purchase order, then click the **Vendor Bills**
smart button to go back to the draft vendor bill:

  - The **PO Matching** smart button displays the matching percentage with the
corresponding purchase order.
  - A smart button displaying the purchase order number appears at the top of the vendor bill.
  - The corresponding purchase order number appears in the **Purchase Order** column of the
vendor bill.

## Bill confirmation

Click **Confirm** when the document is completed. The status changes to **Posted**,
and a journal entry is generated based on the vendor bill information. On confirmation, Odoo assigns
each vendor bill a unique number from a defined sequence.

**Note:**
Once confirmed, a vendor bill can no longer be updated. Click **Reset to draft** if
changes are required.

## Self-billing

Self-billing is a workflow where a customer generates a vendor bill on the supplier's behalf and
sends a copy to the supplier for their records. It removes the need for the supplier to send the
customer a vendor bill and is common in industries where the customer has more reliable transaction
data. It also reduces payment time as the customer does not have to wait for the supplier to issue a
vendor bill.

Odoo supports the generation of self-billing vendor bills and self-billing credit notes, both of
which can be sent by email and via Peppol.

### Configuration

To configure self-billing in Odoo, first create a separate purchase journal specifically for
self-billing:

1. Navigate to **Accounting > Configuration > Journals**.
1. Click the **New** button.
1. In the popup window, click **Purchases Journal**.
1. Enter a **Journal Name**.
1. In the **Advanced Settings** tab, enable **Self Billing**.

**See also:**
Journals

### Create a self-bill

Self-bills can be created both manually and
automatically. When creating self-bills, be sure to
either create them directly from the self-billing purchase journal on the **Accounting Dashboard** or manually
set the **Journal** of the self-bill to the self-billing purchase journal.

**Note:**
The sequence of self-bills contains the database ID
(also known as the internal ID) of the partner, making the sequence unique per partner.

### Send a self-bill

To send a self-bill after creating and
confirming it, click **Send**. In the **Send** popup window, select the sending
methods (i.e., **by Email**, **by Post**, and/or **by Peppol**), and click
**Send**.

**Note:**
  - If sending self-bills via Peppol, first
configure your Peppol registration, then
verify that the vendor is registered with Peppol. To do so, go to **Accounting > Vendors > Vendors**, then go through the contact verification process.
  - Not every Peppol access point supports self-billing. Check with your suppliers to ensure theirs
does.

To send multiple self-bills at once, select them in the journal's list view and click
**Send**. In the popup window that notes how many self-bills will be sent by each method,
click **Send**.

**Important:**
The **Send** button only appears when accessing the list view of the self-billing journal
from the **Accounting Dashboard**; it does not appear when accessing the general vendor
bills list view from the menu.

**Note:**
When sending in bulk, the sending method is determined by the vendor's invoice sending preferences.

## Payment and reconciliation

To register a payment, click on **Pay**. In the **Pay** window, select the
**Journal**, the **Payment Method**, the **Amount**, and the
**Currency**.

When the **Amount** paid is less than the total remaining amount on the vendor bill, the
payment is partial, and the **Payment Difference** field displays the outstanding balance.

The **Memo** field is filled automatically if the **Payment Reference** has been set
correctly on the vendor bill. If the field is empty, select the vendor invoice number as a
reference.

Then click **Create payment**. An **In Payment**/**Partial** banner appears
on the bill until it is reconciled and its status updates to
**Paid**.

**See also:**
  - Payments
  - Reconciliation

## Aged payable report

For an overview of the open vendor bills and their due dates, go to **Accounting > Reporting > Aged payable**.

Click the **(right arrow)** icon next to a vendor to view the details
of all their outstanding bills, including the due dates and amounts.
