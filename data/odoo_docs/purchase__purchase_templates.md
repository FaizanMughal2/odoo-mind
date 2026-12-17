---
title: Purchase templates
source_url: https://www.odoo.com/documentation/20.0/applications/inventory_and_mrp/purchase/manage_deals/purchase_templates.html
module: purchase
license: CC BY-SA 4.0, (c) Odoo S.A. Source: https://github.com/odoo/documentation
---

# Purchase templates

*Purchase templates* are an agreement type that allow for the repeated creation of requests for
quotations (RFQs) for recurring purchases. Products can then be added and quantities can be changed,
as needed. |Pts| can be used for multiple vendors, saving time and simplifying the |RFQ| process.

|Pts| differ from *blanket orders* in that a blanket order is a large order
split into several deliveries, therefore all |RFQs| must be for the same vendor. |PTs| can be
replicated for multiple vendors, and can copy over quantities, which is useful when placing frequent
orders.

## Configuration

First, navigate to **Purchase app > Configuration > Settings**. Under the
**Orders** section, tick the **Purchase Agreements** checkbox. Click
**Save** to save the changes.

## Create a new template

Navigate **Purchase app > Orders > Purchase Agreements** and click **New**.

Select a **Vendor** from the drop-down list.

**Tip:**
To make this template available to use with multiple vendors, leave the **Vendor** field
blank.

In the **Agreement Type** field, select **Purchase Template** from the drop-down.

Confirm the information in the remaining fields is correct, or update as needed.

On the **Products** tab, click **Add a line**, and select the desired product.
Update the **Quantity**, and set the **Unit Price**.

**Important:**
When adding products to a new blanket order, the pre-existing prices of products are not
automatically added to the product lines. Instead, the prices **must** be manually assigned, by
changing the value in the **Unit Price** column to an agreed-upon price with the listed
vendor. Otherwise, the price will remain `0`.

After adding all necessary products, click **Confirm**.

### Create a new RFQ from a purchase template

After confirming a |pt|, new quotations can be created directly from the |pt| form. |RFQs| using
this form are pre-populated with information based on the rules set in the form. Additionally, new
quotations are automatically linked to this |pt| form, via the **RFQs/Orders** smart button at the top of the form.

To create a new quotation, click **New Quotation**. This opens a new |RFQ|, that is pre-populated with the correct information, depending on
the settings configured on the |pt| form.

If there was no vendor identified on the |pt|, choose a **Vendor** from the drop-down list.
Products can be added to the |RFQ| by clicking **Add a product** in the **Products**
tab. To remove a product, click the **(trash)** icon at the far-right of
the product line.

From the new |RFQ| form, click **Send by Email** to compose and send an email to the listed
vendor. Click **Print RFQ** to generate a printable PDF of the quotation; or, once ready,
click **Confirm Order** to confirm the purchase order.

After confirming the order, return to the |pt| via the breadcrumbs. The **RFQs/Orders** smart button has been updated to list the confirmed order.
