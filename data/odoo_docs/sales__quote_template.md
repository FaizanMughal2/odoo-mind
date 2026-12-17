---
title: Quotation and section templates
source_url: https://www.odoo.com/documentation/20.0/applications/sales/sales/sales_quotations/quote_template.html
module: sales
license: CC BY-SA 4.0, (c) Odoo S.A. Source: https://github.com/odoo/documentation
---

# Quotation and section templates

Quotation and section templates are reusable building blocks for quotations in Odoo's **Sales** app.
A quotation template prefills an entire quotation. A section template prefills one section of a
quotation.

Use templates for products or services that are sold often. Templates let salespeople send tailored
quotations faster, without building each quotation from scratch.

Both template types are permanently enabled features in the **Sales** app. No settings need to be
activated before creating them.

## Create a quotation or section template

Create a quotation or section template by going to **Sales app > Configuration > Templates**. The *Templates* page displays, where quotation and section templates can be created,
viewed, and edited.

Click **New** to open a blank template form. Fill in the fields described in the following
list, then add products to the template:

- **Template**: The name of the template.
- **Type**: Set the template type to **Quotation** or **Section**. The
**Quotation** option is the default.
- **Quote calculator**: Links to a new or existing spreadsheet that performs complex
calculations for the template. When a spreadsheet is selected, a **Quote calculator**
smart button displays on the sales quotation form.
- **Share**: Makes the template accessible to specific sales teams. Select which teams can
access it in the **Sales Team** field. Leave blank to make it visible to all database
users.
- **Company**: Restricts the template to one company in a multi-company environment.

Section templates have only the *Lines* tab. The *Terms & Conditions*, *Quote Builder*, and
*Settings* tabs are available only on quotation templates.

In the *Lines* tab, three kinds of lines can be added. Products are added by clicking **Add a product** or **Catalog**. Sections are added by clicking **Add a section** and
organize products under headers. Notes are added by clicking **Add a note** and hold extra
information such as warranty details or terms.

### Add a product

Add a product to a template by clicking **Add a product** in the *Lines* tab and selecting
the product. Templates do not support combo products due to the product variations the combo
requires.

To add a product, follow these steps:

1. Click **Add a product**. A blank field appears in the **Product** column.
1. Type the product name in the **Product** field, then select the product from the
drop-down menu.
1. Edit the **Quantity** field if needed. The default quantity is `1`.
1. To reorder the line, drag the **(six-squares)** icon on the left
side of the line to the desired position.

To add several products at once, click **Catalog** instead of **Add a product**. On
the Product catalog page, select multiple
products and quantities, and click **Back to Template** to return to the template.

**Tip:**
It is possible to add event-related products (booths and registrations) to quotation templates.
To do so, click the **Product** field, type in `Event`, and select the desired
event-related product from the resulting drop-down menu.

### Add sections to a quotation or section template

Add a section to a template by clicking **Add a section** in the *Lines* tab and typing the
section name. A section is a header that groups the lines of a quotation. In a section template, an
added section becomes a subsection.

To add a section, follow these steps:

1. Click **Add a section**. A blank field appears.
1. Type the section name and, if needed, a description. Click outside the field to save it.
1. To reorder the section, drag the **(six-squares)** icon on the
left side of the line to the desired position.
1. Add products below the section header to include them in
the section.

The section header can set the quantity and unit for every product in the section at once. Enter the
new values in the **Quantity** and **Unit** fields on the section header line. Odoo
updates the **Quantity** and **Unit** fields of every product in that section
automatically.

#### Configuration options in the section header drop-down menu

More section configuration options are available from the **(vertical ellipsis)** icon on the section header line. The following list describes the drop-down menu options:

- **Add a line**: Adds a product line to the section.
- **Add a subsection**: Adds a section inside the current
section.
- **Hide Prices**: Shows the product list and section subtotal, but
hides individual product prices on the customer portal and on the quotation or sales order PDF. A
**(Hide Prices)** icon appears on the section header. To disable it,
select **Show Prices** from the same menu.
- **Hide Composition**: Shows only the section header and subtotal and
hides the products on the customer portal and on the quotation or sales order. Products appear
grayed out on the template, and a **(Hide Composition)** icon appears
on the section header. To disable it, select **Show Composition** from
the same menu.
- **Set Optional**: Turns the section into an optional products section. A **(Set Optional)** icon appears on the section header. To disable it, select   **Unset Optional** from the same menu.
- **Add a note**: Adds a note
inside the section.
- **Move Up**: Moves the section and its contents up one line.
- **Move Down**: Moves the section and its contents down one line.
- **Duplicate**: Copies the section and its contents directly below the
original section.
- **Delete**: Removes the section and every product and note inside it.

**See also:**
  - Optional products

### Add notes to a template

Add a note to a template by clicking **Add a note** in the *Lines* tab and typing the text.
A note appears on the quotation as text for the customer.

To add a note, follow these steps:

1. Click **Add a note**. A blank field appears.
1. Type the note, then click outside the field to save it.
1. To reorder the note, drag the **(six-squares)** icon on the left
side of the line to the desired position.

### Delete a line from a template

Delete any product, section, or note from the *Lines* tab by clicking the **(remove record)** icon on the far-right side of that line. Deleting a section also deletes
every product and note inside it.

### Add Terms & Conditions to a quotation template

Add terms and conditions to a quotation template by typing them in the *Terms & Conditions* tab of
the template form. Use the tab for contractual points, such as returns and refunds, warranty, and
after-sale services.

Terms and conditions are optional. A quotation template can be saved without them. The *Terms &
Conditions* tab is not available on section templates.

For company-wide terms that apply to every quotation, see the Odoo documentation on default terms and conditions.

### Use the PDF quote builder in a quotation template

**Important:**
The *Quote Builder* tab requires the PDF Quote builder setting. If the setting is not enabled, the tab does not
appear on the quotation template form. The tab is not available on section templates.

The *Quote Builder* tab assigns specific headers and footers to a quotation template. Those headers and footers are available
on a quotation only when the quotation template is applied to it.

### Configure quotation template settings

The *Settings* tab of a quotation template controls how quotations are confirmed and which journal
invoices them. The tab has a *Confirmation* and an *Invoicing* section. The *Settings* tab is not
available on section templates.

The following list describes the fields in the *Confirmation* section:

- **Quotation Validity**: The number of days the quotation template is valid. The default
value of `0` keeps the template valid indefinitely.
- **Online Signature**: A global setting that applies to all sales orders. It requests an
online signature from the customer to confirm an order, even if *Online Signature* isn't enabled
on the **Sales** *Settings* page.
- **Prepayment**: A global setting that applies to all sales orders. It sets the percentage
of the sales order total that the customer must pay before the order is confirmed. It allows
online payment, even if *Online Payment* isn't enabled on the Sales *Settings* page.

**Note:**
**Online Signature** and **Prepayment** can be enabled at the same time. When
both are enabled, the customer must sign **and** pay to confirm an order.

- **Confirmation Mail**: The email template sent to the customer when an order is confirmed.
Select an existing email template or create a new one.

In the *Invoicing* section, the **Invoicing Journal** field sets the journal that invoices
every sales order from the quotation template. If the field is empty, Odoo uses the sales journal
with the lowest sequence.

#### Create a confirmation email template from a quotation template

Create a confirmation email template directly from the quotation template by typing a new name in
the **Confirmation Mail** field. The field is in the *Confirmation* section of the quotation
template's *Settings* tab.

To create the confirmation email template, follow these steps:

1. In the **Confirmation Mail** field, type the name of the new email template.
1. From the drop-down menu, select either **Create** or **Create and edit**.

  - Selecting **Create** saves the email template immediately. It can be edited later.
  - Selecting **Create and edit** saves the email template and opens the *Create
Confirmation Mail* pop-up window, where the email template can be configured.
1. Click **Save & Close** to save the email template and return to the quotation template
form.

### Create a template from an existing quotation or sales order

Create a quotation template from an existing quotation or sales order with the **Save as template** action. Create a section template from an existing section with the **Save as Template** option on the section header line.

#### Save a quotation or sales order as a quotation template

1. In the **Sales** app, open the desired quotation or sales order from the *Quotations* dashboard.
1. Click the **Actions** icon at the top of the form.
1. Select **Save as template**.
1. Configure the **Template** name, **Type**, **Quote calculator**, and
**Share** fields.

#### Save a section as a section template

1. Go to **Sales app > Orders**, select **Quotations** or **Orders**,
and open the desired quotation or sales order.
1. On the section header line, click the **(vertical ellipsis menu)**
icon on the right side.
1. Select **Save as Template**. Odoo saves the section as a section template
with the same name as the section.

A section template can be saved even if the section contains no products. Any subsections or notes
inside the section are saved with the template.

To find a section template, go to **Sales app > Configuration > Templates**. In the
search bar, delete the **Quotation Templates** filter to display all template types.

## Use quotation templates

When creating a quotation, choose a preconfigured
template from the **Quotation Template** drop-down menu. The order of the templates in the
**Quotation Template** field is determined by the order of the templates in the Quotation
Templates form. The order of the quotations in the Quotation Templates form does **not** affect
anything else.

**See also:**
  - Get signature to validate
  - Get paid to validate
  - Tutorial: Quote Calculator Basics <quote-calculator_>
