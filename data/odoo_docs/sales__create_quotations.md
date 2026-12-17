---
title: Create quotations
source_url: https://www.odoo.com/documentation/20.0/applications/sales/sales/sales_quotations/create_quotations.html
module: sales
license: CC BY-SA 4.0, (c) Odoo S.A. Source: https://github.com/odoo/documentation
---

# Create quotations

In Odoo **Sales**, quotations can be created and sent to customers. Once a quotation has been
confirmed, it officially turns into a *sales order*, which can then be invoiced and paid for.

## Configuration

To access these setting options, navigate to **Sales app > Configuration > Settings**, and scroll to the **Quotations & Orders** section.

- **Mandatory Product**: Prevents sales without a linked product from being completed.
- **Online Signature**: Requests an online signature by default to validate orders. This may
be changed on individual orders.
- **Online Payment**: Requests online prepayment from customers to confirm orders. The
payment may be full or partial. When this option is active, an additional field
(**Payment X %**) appears. A demo with the current payment provider may be configured by
clicking the **Configure Demo** button. Other providers may be selected by clicking
**View Other Providers**.
- **Default Quotation Validity**: Determines a set amount (in **days**) that
quotations remain valid for. This default may be changed per order.
- **Sale Warnings**: Issues warning messages to database users about orders that include
specific products or customers.
- **PDF Quote builder**: Customizes the look of quotations with header pages, product
descriptions, footer pages, and more.
- **Display Product Images**: Allows product images to be displayed on PDFs and online
quotations.
- **Lock Confirmed Sales**: Ensures that orders cannot be edited once confirmed.
- **Pro-Forma Invoice**: Allows pro-forma invoices to be sent to customers ahead of regular
invoices.

To activate any of these settings, click the checkbox beside the desired options. Then, click
**Save**. The values set in the **Online Signature**, **Online Payment**,
**Default Quotation Validity**, and **Display Product Images** fields are
company-specific. In a multi-company database, these must be set for each individual company.

## Quotations dashboard

The *Quotations* dashboard is the page that appears when the **Sales app** is opened.

By default, the **Quotations** dashboard displays all quotations in the database related to
the current user, as indicated by the default **My Quotations** filter present in the search
bar.

**Note:**
To view *all* quotations in the database, remove the **My Quotations** filter from the
search bar.

Quotations on this page appear in a default list view, but can also be viewed in a
**Kanban** view, **Calendar**,
**Pivot** table, **Graph**, or
**Activity** view.

To view or modify any listed quotation from the **Quotations** dashboard, click on the
desired quotation line from the list, and Odoo reveals the specific form for that selected
quotation.

## Create a quotation

To create a quotation, open the **Sales app**, and click the **New** button, in
the upper-left corner of the main **Quotations** dashboard.

If quotation templates exist, the **New** button becomes a drop-down
menu that lists them. Select or edit an existing template from the **New** drop-down menu to
apply it. Templates are listed in the same order as on the *Templates* page. To change a template,
click the **(Edit)** icon.

**Important:**
The **New** button is **only** present if the **Quotations** dashboard is in list
or Kanban view.

Clicking the **New** button reveals a blank quotation form, with various fields and tabs to
configure.

Begin by entering the customer's name in the **Customer** field at the top of the form. This
is a **required** field.

If the customer's information is already in the database, the **Invoice Address** and
**Delivery Address** fields auto-populate with the saved information for those respective
fields, based on the data from that customer's contact record (found in the **Contacts**
application).

If the customer was referred by another customer or contact, enter their name in the
**Referrer** field.

If a **Referrer** is selected, a new field, **Commission Plan** appears, in which a
commission can be selected from the drop-down menu. This commission is rewarded to the contact
selected in the **Referrer** field.

Next, if they have not already been auto-populated with the customer's information, enter the
appropriate addresses in the **Invoice Address** and **Delivery Address** fields.
Both of these fields are **required**.

The default date that appears in the **Expiration** field is based on the number configured
in the Default Quotation Validity setting (in
**Sales app > Configuration > Settings**).

**Tip:**
When using a quotation template, the date in the **Expiration** field is based on the
**Quotation Validity** figure on the template form.

If the quotation is for a recurring product or subscription, select the desired **Recurring Plan** from that specific drop-down menu.

If desired, select a specific **Pricelist** to be applied to this quotation.

Lastly, select any specific **Payment Terms** to be used for this quotation.

### Order Lines tab

The first tab on the quotation form is the *Order Lines* tab. In this tab, products may be added to
the quotation by the *Description* column or through the *Product Catalog*.

To add a product using the *Description* column, type the product's name. If it exists in the
database, it appears as an autocomplete option and can be clicked to configure as desired and added
to the order. If the product does not exist in the database, enter the desired name and relevant
information like quantity and price.

**Important:**
Products added to sales quotations by manually entering a name and price are **not** added to the
database. They only exist on the quotation/sales order where they were typed into the
*Description* column.

To add a product through the *Product Catalog*, click **Catalog** to reveal a separate page
showcasing every item and potential product variant in an organized catalog display. Items can be
organized by **Product Category** and **Attributes**.

From here, locate the desired items, click the **Add** button on
the product card, and adjust the quantity, if needed. When complete, click the **Back to Quotation** button in the upper-left corner to return to the quotation, where the newly selected
catalog items can be found in the *Order Lines* tab.

If multiple items should be presented in a more organized way on the quotation, click **Add Section**, enter a name for the section, and drag-and-drop that section heading in the desired
location amongst the items in the **Order Lines** tab. The section heading appears in bold
and a sub-total for all products in a section is displayed. If section templates exist, click
**Add Section** and select an existing template from the drop-down menu.

To present related products alongside the core product to the customer, create an optional product section. For example, if the customer wants to buy a
car, an optional product that could be offered is a *Trailer Hitch*.

If needed, click **Add Note** beneath a certain product line to add a custom note about that
specific product. The note appears in italics. Then, if needed, proceed to drag-and-drop the note
beneath the desired product line.

Beneath the product lines, there are buttons that can be clicked to apply any of the following:
**Coupon Code**, **Promotions**, **Discount**, and **Add shipping**.

**See also:**
  - Optional products
  - Ewallets giftcards
  - Loyalty discount
  - Pricing
  - Product catalog

### Other Info tab

In the *Other Info* tab, there are various quotation-related configurations separated into four
different sections: **Sales**, **Delivery**, **Invoicing**, and
**Tracking**.

**Note:**
Some fields **only** appear if specific settings and options have been configured.

#### Sales section

In the **Sales** section of the *Other Info* tab, there are sales specific fields that can
be configured.

- **Salesperson**: Assign a salesperson from the drop-down menu to be associated with this
quotation. The user who originally created the quotation is selected in this field by default.
- **Sales Team**: Assign a specific sales team to this quotation. If the selected
**Salesperson** is a member of a sales team, that team is auto-populated in the field.
- **Company**: Select a company from the drop-down menu that this quotation should be
associated with. This field only appears when working in a multi-company environment.
- **Online signature**: Click this checkbox to request an online signature from the customer
to confirm the order. This field only appears if the *Online Signature* setting has been enabled.
- **Online payment**: Click this checkbox and enter a desired percentage in the adjacent
field to request an online payment from the customer (for that designated percentage of the total
amount) to confirm the order. This field only appears if the *Online Payment* setting has been
enabled.
- **Customer Reference**: Enter a custom reference ID for this customer. The entered
reference ID can contain letters, numbers, or a mix of both.
- **Tags**: Add specific tags to the quotation for added organization and enhanced
searchability in the Odoo **Sales** application. Multiple tags can be added, if necessary.

#### Delivery section

In the **Delivery** section of the *Other Info* tab, there are delivery-specific fields that
can be configured.

- **Shipping Weight**: Displays the weight of the items being shipped. This field is not
modifiable. Product weight is configured on individual product forms.
- **Incoterm**: Select an Incoterm (International Commercial Term) to use as predefined
commercial terms for international transactions.
- **Incoterm Location**: If an Incoterm is being used, enter the international location in
this field.
- **Shipping Policy**: Select a desired shipping policy from the drop-down menu. If all
products are delivered at once, the delivery order is scheduled based on the greatest product lead
time. Otherwise, it is based on the shortest lead time. The available options are **As soon as possible** or **When all products are ready**.
- **Delivery Date**: Click into the empty field to reveal a calendar popover, from which a
customer delivery date can be selected. If no custom date is required, refer to the
**Expected** date listed to the right of that field.

#### Invoicing section

In the **Invoicing** section of the *Other Info* tab, there are invoicing specific fields
that can be configured.

- **Fiscal Position**: Select a fiscal position to be used to adapt taxes and accounts for
particular customers or sales orders/invoices. The default value comes from the customer. If a
selection is made in this field, an **Update Taxes** clickable link and
icon appear. When clicked, the taxes for this particular customer and quotation are updated. A
confirmation window appears as well.
- **Analytic Account**: Select an analytic account to apply to this customer/quotation.

#### Tracking section

In the **Tracking** section of the *Other Info* tab, there are tracking-specific fields that
can be configured.

- **Source Document**: Enter the reference of the document that generated the
quotation/sales order, if applicable.
- **Opportunity**: Select the specific opportunity (from the **CRM** app) related to this
quotation, if applicable.
- **Campaign**: Select the marketing campaign related to this quotation, if applicable.
- **Medium**: Select the method by which this quotation originated (e.g., *Email*), if
applicable.
- **Source**: Select the source of the link used to generate this quotation (e.g.,
*Facebook*), if applicable.

**See also:**
Link tracker

### Notes tab

In the *Notes* tab of the quotation form, enter any specific internal notes about the quotation and
customer, if desired.

## Send and confirm a quotation

Once all the necessary fields and tabs have been configured, it is time to send the quotation to the
customer for confirmation. Upon confirmation, the quotation turns into an official sales order.

At the top of the form, there is a series of buttons:

- **Send by Email**: When clicked, a pop-up window appears with the customer's name and
email address in the **Recipients** field, the quotation (and reference ID) in the
**Subject** field, and a brief default message in the body of the email, which can be
modified if needed.

Below that, a PDF copy of the quotation is attached. When ready, click **Send** to send
the quotation via email to the customer so they can review and confirm it.
- **Send PRO-FORMA Invoice**: This button **only** appears if the *Pro-Forma Invoice*
setting has been enabled. When clicked, a pop-up window appears with the customer's name and email
address in the **Recipients** field, the *Proforma* invoice (and reference ID) in the
**Subject** field, and a brief default message in the body of the email, which can be
modified if needed.

Below that, a PDF copy of the quotation is attached. When ready, click **Send** to send
the quotation via email to the customer so they can review and confirm it.
- **Confirm**: When clicked, the quotation is confirmed, and the status changes to
**Sales Order**.
- **Preview**: When clicked, Odoo reveals a preview of the quotation the customer sees when
they log into their customer portal. To go back to the quotation, click the
**Home menu** icon to open the Odoo home page. Go to
**Sales app > Orders > Quotations** and select the desired quotation.
- **Cancel**: When clicked, the quotation is canceled.

**Note:**
If the *Lock Confirmed Sales* setting is enabled, the sales order becomes **Locked** and
is indicated as such on the sales order form.

At this point, the quotation has been confirmed, turned into a sales order, and is now ready to be
invoiced and paid for.

For more information about invoicing, refer to Invoice based on delivered or ordered quantities.

## Bulk cancel quotations or sales orders

Quotations can be canceled at any stage, including after being confirmed as sales orders.

To cancel multiple quotations or sales orders:

1. Go to **Sales app > Orders > Quotations**. The dashboard opens in list view by
default.
1. In the search bar, remove the **My Quotations** filter.
1. Click the search bar and select the **Quotations** filter, the **Sales Orders**
filter, or both.
1. Select the checkbox on the left side of each record to cancel. To select every record in the
table, select the checkbox in the column header. The number of selected records appears at the
top of the page.
1. Click the **Actions** button, then select **Cancel**.

1. In the *Cancel* confirmation pop-up window, click **Cancel**.

Cancellation fails when an order is associated with an ongoing subscription that has an invoice. In
that case, an error message displays.

**See also:**
  - Quote template
  - Deadline
  - Get signature to validate
  - Get paid to validate
  - Pdf quote builder
  - Proforma
