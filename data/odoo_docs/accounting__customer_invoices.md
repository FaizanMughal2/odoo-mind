---
title: Customer invoices
source_url: https://www.odoo.com/documentation/20.0/applications/finance/accounting/customer_invoices.html
module: accounting
license: CC BY-SA 4.0, (c) Odoo S.A. Source: https://github.com/odoo/documentation
---

# Customer invoices

A customer invoice is a document issued by a company for products and/or services sold to a
customer. It records receivables as they are sent to customers. Customer invoices can include
amounts due for the goods and/or services provided, applicable sales taxes, shipping and handling
fees, and other charges. Odoo supports multiple invoicing and payment workflows.

From draft invoice to profit and loss report, the process involves several steps once the goods (or
services) have been ordered/shipped (or rendered) to a customer, depending on the invoicing policy:

- Invoice from orders
- Creation
- Confirmation
- Sending
- Paymentandreconciliation
- Followup
- Reporting

## Invoice from orders

Depending on the specific business scenario, Odoo automates the creation of customer invoices by
generating draft invoices directly from source documents, such as sales orders, recurring subscriptions, ecommerce orders or point of sale orders.

### Sales

Standard sales workflows convert approved quotations into sales orders, which then generate draft
invoices. The different invoicing options are:

-  Invoicing manually: Manually create draft invoices directly from the sales order using the
**Create Invoice** button.
-  Depending on the invoicing policy configured, **Ordered quantities** invoicing
(before delivery) or **Delivered quantities** invoicing.

**Note:**
  - With manual invoicing, salespeople can create custom invoices for products or services, with
options to charge the entire order, specific lines, or fixed/percentage advance payments.
  - Invoices can be generated directly from the Repairs app sales orders to invoice after-sales services.

**Tip:**
To create a consolidated invoice for all sales orders linked to the same customer, follow these
steps:

  1. Go to **Sales > Orders > Orders**, and use the search bar to
**Group By** **Customer**.
  1. Click the **(down arrow)** icon to expand the list of sales
orders for the desired customer.
  1. Select the relevant sales orders with **Invoice Status** set to **To Invoice**, ensuring all selected orders share the same invoicing address and the same delivery
address.
  1. Click **Create Invoices**.
  1. In the **Create invoice(s)** window, keep the **Consolidated Billing** option
enabled, and set the **Timesheets Period**, if needed.
  1. Click **Create Draft**.

**See also:**
Proforma

#### Contracts

Under the terms of a contract with a customer, invoices can be generated periodically or at the end
of the contract based on the following:

- Time and materials: Based on recorded hours
and materials used, as documented in timesheets or purchase records.
- Fixed products/services: Based on predefined products or services as outlined in a sales order
linked to the contract.

**Note:**
This invoicing method is commonly used by service companies that bill primarily on a
time-and-materials basis. In contrast, service companies that invoice at a fixed price typically
follow a standard sales order process.

**See also:**
Milestone

### Subscriptions

Invoices for subscriptions or recurring contracts are generated
automatically at regular intervals. The billing period and specific services or products included
are defined in the configured recurring plans.

### eCommerce

Invoices for ecommerce orders are generated once the order has
been fully paid.

### Point of Sale

Invoices for point of sale orders can be
generated for registered customers.

## Manual invoice creation

Draft invoices can be created manually from the **Sales** journal in the
**Accounting Dashboard**.

An invoice must include the required information to enable the customer to pay promptly for their
goods and services. Make sure the following fields are appropriately completed:

- **Customer**: When a customer is selected, Odoo automatically pulls information from the
customer record, such as the invoice address,
preferred payment terms,
fiscal positions, receivable account, and more onto the invoice.
To change these values for this specific invoice, edit them directly on the invoice. To apply them
for future invoices, update the values on the contact record.
- **Invoice Date**: If not set manually, this field is automatically set as the current date
upon confirmation.
- **Due Date** or payment terms: To specify when
the customer has to pay the invoice.
- **Journal**: Automatically set and can be changed if needed.
- Currency: If the invoice's currency differs from the
company's currency, the currency exchange rate is automatically displayed.

In the **Invoice Lines** tab:

- **Product**: Click **Add a line**, then search for and select the product.
- **Quantity**
- **Price**
- Taxes (if applicable)

To access the product catalog and view all items in an organized display, click Catalog. When the products and quantities are selected, click
**Back to Invoice** to return to the invoice; the selected catalog items will appear in the
invoice lines.

**Tip:**
To display the total amount of the invoice in words, go to **Accounting > Configuration > Settings** and activate the **Total amount of invoice in letters**
option.

The **Journal Items** tab displays the accounting entries created. Additional invoice
information, such as the **Customer Reference**, **Payment Reference**, Fiscal Positions, Incoterms, and more, can
be added or modified in the **Other Info** tab.

**Note:**
Odoo initially creates invoices in **Draft** status. Draft invoices have no accounting
impact until they are confirmed.

**See also:**
Proforma

## Invoice confirmation

Click **Confirm** when the invoice is completed. The invoice's status changes to
**Posted**, and a journal entry is created based on the invoice configuration. On
confirmation, Odoo assigns each invoice a unique number from a defined sequence.

**Note:**
  - Once confirmed, an invoice can no longer be updated. Click **Reset to draft** if
changes are needed.
  - If required, invoices and other journal entries can be locked once posted using the
Secure posted entries with hash feature.

## Invoice sending

To set a preferred **Invoice sending** method for a customer, go to
**Accounting > Customers > Customers** and select the customer. In the
**Accounting** tab of the contact form, select the preferred **Invoice sending**
method in the **Customer Invoices** section.

**Note:**
Sending letters in Odoo requires In-App Purchase (IAP)
credit or tokens.

To send the invoice to the customer, navigate back to the invoice record and follow these steps:

1. Click **Send**.
1. If the default invoice layout has not been customized
yet, a **Configure your document layout** pop-up window appears. Configure the layout and
click **Continue**.

**Note:**
    - The document layout can be changed at any time in the general settings.
    - To add a QR code for banking app payments to the invoice, enable the **QR Code**
option in the **Configure Your Document Layout** window. To modify this option, go
to **Accounting > Configuration > Settings**, scroll down to the
**Customer Payments** section, and enable/disable the **QR Codes** option.

1. In the **Send** window:

  - If a preferred **Invoice sending** method was set in the contact form, it is selected
by default. Select another one if needed.
  - If no preferred **Invoice sending** method was set in the contact form, select the
method to use for sending the invoice to the customer.

1. Click **Send** if the **by Email** option is selected, or click
**Download**.

### Sending multiple invoices

To send multiple invoices, go to **Accounting > Customers > Invoices**,
select them in the **Invoices** list view, and click **Send**. The
**Send** window displays the number of selected invoices to send by email.

After clicking **Send**, a banner is added to the selected invoices to indicate they are
part of an ongoing send batch. This helps prevent the process from being triggered manually again,
as exceptionally large batches may take some time to complete.

To check all invoices that have not yet been sent, go to **Accounting > Customers > Invoices**. In the **Invoices** list view, click into the search bar and filter on
**Not Sent**.

## Payment and reconciliation

In Odoo, an invoice is considered **Paid** when the associated accounting entry has been
reconciled with a corresponding bank transaction.

**See also:**
  - Payments
  - Reconciliation

## Payment follow-up

Odoo's follow-up actions help companies follow up on customer invoices.
Different actions can be set up to remind customers to pay their outstanding invoices, depending on
how much the customer is overdue. These actions are bundled into follow-up levels that trigger when
an invoice is overdue by a certain number of days. If there are multiple overdue invoices for the
same customer, the actions are performed on the most overdue invoice.

## Reporting

### Partner reports

#### Partner Ledger

The **Partner Ledger** report shows the balance of customers and suppliers. To access it,
go to **Accounting > Reporting > Partner Ledger**.

#### Aged Receivable

To review outstanding customer invoices and their related due dates, use the Aged Receivable report. To access it, go to **Accounting > Reporting > Aged Receivable**.

#### Aged Payable

To review outstanding vendor bills and their related due dates, use the Aged Payable report. To access it, go to **Accounting > Reporting > Aged Payable**.

### Profit and Loss

The Profit and Loss statement shows details of income
and expenses.

### Balance sheet

The Balance Sheet summarizes the company's assets,
liabilities, and equity at a specific time.
