---
title: Document digitization
source_url: https://www.odoo.com/documentation/20.0/applications/finance/accounting/vendor_bills/invoice_digitization.html
module: accounting
license: CC BY-SA 4.0, (c) Odoo S.A. Source: https://github.com/odoo/documentation
---

# Document digitization

Document digitization refers to the process of converting paper or digital documents into records
in a database. Using OCR (optical character recognition) and artificial intelligence
technologies, Odoo reads the content and automatically creates and fills in the record's details.
This process is mainly used for vendor bills (or refunds).

**Note:**
Although less common, this digitization process can also be applied to customer invoices and
credit notes. The settings need to be
adjusted accordingly.

**See also:**
  - [Test Odoo's invoice digitization](https://www.odoo.com/app/invoice-automation)
  - [Odoo Tutorials: Vendor Bill Digitization](https://www.odoo.com/slides/slide/vendor-bill-digitization-7065)
  - In app purchase

## Configuration

Go to **Accounting > Configuration > Settings** and navigate to the
**Digitization** section. Enable the **Document Digitization** option and choose
whether **Vendor Bills** should be processed automatically or on demand.

**Note:**
If the **Single Invoice Line Per Tax** option is enabled, only one line is created per
tax in the new vendor bill, regardless of the number of lines on it.

## Vendor bills upload

Vendor bills are uploaded manually or sent to a
designated email alias to be digitized. They can
also be automatically posted for selected
vendors.

**Note:**
Once the bill is uploaded, the document preview appears on the right side of the screen.

**See also:**
Vendor bills

### Manual upload

In the Accounting dashboard, drag and drop vendor bills into the desired purchase journal or click
**Upload** on the purchase journal.

### Upload via email alias

Vendor bills can be uploaded via an email alias associated with the relevant journal in two ways:

- scanned from a connected scanner configured to send email to an email alias;
- sent directly to an email alias.

Each PDF attached to the email is automatically converted into a new draft vendor bill.

**Note:**
  - Only PDF and XML formats are processed via an email alias associated with a journal.
  - JPEG files must be processed via email alias in the Documents app.

To add an email alias to a journal, follow these steps:

1. Make sure an alias domain has been
configured.
1. The default email alias `vendor-bills@` followed by the alias domain is automatically created
and available in the **Advanced Settings** tab of the **Vendor Bills** journal.
1. To change a default email alias, go to **Accounting > Configuration > Journals**, select the corresponding journal, and edit the **Email Alias** in the
**Advanced Settings** tab.
1. Configure the connected scanner to send scanned documents to the email alias, if needed.

**Note:**
Alternatively, an email alias in the Documents app can be used
to automatically send vendor bills to the **Finance** folder (e.g., `inbox-financial@example.odoo.com`).

### Automatic vendor bill posting

**Note:**
To use the **Auto-post bills** option, the **Digitize automatically** setting in
the Document Digitization section must be
enabled for vendor bills.

To automatically post digitized vendor bills for specific vendors, go to **Accounting > Vendors > Vendors** and click the desired vendor. In the **Accounting** tab of the
contact form, select an **Auto-post bills** option in the **Automation** section:

- **Always**
- **Ask after 3 validations without edits**: When the third uploaded bill is confirmed
without any edits, an **Autopost Bills** window appears. The following options can be
chosen: **Activate auto-validation**, **Ask me later**, or **Never for this vendor**.
- **Never**

**Note:**
Since automation is triggered after three validated bills without edits, the contact name must
already exist in the database, and each uploaded vendor bill must include a bill date.

## Digitization and data recognition with AI

Depending on the settings, documents are either
automatically digitized or require manual processing if digitization is set to on-demand only.

To manually digitize an uploaded document, click **Digitize document**.

Once the document has been digitized, a blue banner appears; click **Refresh**. Review and correct any information uploaded during digitization: click on the
related field(s) to edit them, or click **Reload AI data** to refresh the data.

Then, click **Confirm** to post the document.

**Tip:**
Once a document has been digitized, if the vendor does not yet exist in the database but the OCR
identified a VAT number in the document, the vendor can be created using the partner autocomplete feature, which requires
IAP credits.

**Note:**
The following vendor bill fields are recognized by OCR:

  - **Vendor**, **Bill Reference**, **Bill Date**, **Payment Reference** (only in the Belgian +++xxx/xxxx/xxxxx+++ format), **Recipient Bank**,
**Due Date**, and the currency (in a multi-currency environment and if the currency is activated).
  - From the **Invoice Lines** tab: **Product** description/label,
**Quantity**, unit **Price**, **Taxes** (if the tax is activated), **Untaxed Amount**, and **Total**.

## Purchase order matching

When a digitized vendor bill is recognized by OCR (optical character recognition), Odoo
searches the database for a matching purchase order. If found, the vendor bill can be manually
matched with the existing open purchase order lines.

**Tip:**
  - Electronic vendor bills with embedded XML ensure more accurate and efficient processing.
  - Alternatively, the Auto-complete feature
can transfer information from the purchase order to the vendor bill, without requiring OCR.

## Pricing

The document digitization feature is an In-App Purchase (IAP) service requiring prepaid credits.
Digitizing one document uses one credit.

To buy credits, go to the Settings app or **Accounting > Configuration > Settings**, navigate to the **Digitization** section, and click
**Buy credits**.

**Note:**
  - Odoo Enterprise users with a valid subscription get free credits to test IAP features before
purchasing more credits for the database. This includes demo/training databases, educational
databases, and one-app-free databases.
  - XML files don't require OCR credits because they contain structured data that can be processed
directly, without OCR.

**See also:**
  - [Odoo In-App Purchase Privacy Policy](https://iap.odoo.com/privacy#header_6)
  - In app purchase
