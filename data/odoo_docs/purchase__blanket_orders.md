---
title: Blanket orders
source_url: https://www.odoo.com/documentation/20.0/applications/inventory_and_mrp/purchase/manage_deals/blanket_orders.html
module: purchase
license: CC BY-SA 4.0, (c) Odoo S.A. Source: https://github.com/odoo/documentation
---

# Blanket orders

Blanket orders are long-term purchase agreements between a company and a vendor to deliver products
on a recurring basis with predetermined pricing.

Blanket orders are helpful when products are consistently purchased from the same vendor, but in
different quantities, and at different times.

By simplifying the ordering process, blanket orders not only save time, they also save money, since
they can be advantageous when negotiating bulk pricing with vendors.

## Create a new blanket order

To create blanket orders, enable the *Purchase Agreements* feature from the *Purchase* app settings.
Navigate to **Purchase app > Configuration > Settings**, and under the
**Orders** section, click the checkbox for **Purchase Agreements**. Then click
**Save** to implement the changes.

**Note:**
In addition to creating blanket orders, the *Purchase Agreements* setting also allows users to
create alternative requests for quotation (RfQs).

To create a blanket order, go to **Purchase app > Orders > Purchase Agreements**,
and click **New**. This opens a new purchase agreement form.

Configure the following fields in the new purchase agreement form to establish predetermined rules
for the recurring long-term agreement:

- **Vendor**: the supplier to whom this agreement is tied, either once or on a recurring
basis. The vendor can be selected directly from the drop-down menu next to this field.
- **Buyer**: the user assigned to this specific blanket order. By default, this is the user
who created the agreement; the user can be changed directly from the drop-down menu next to this
field.
- **Agreement Type**: the type of purchase agreement this blanket order is classified as.
Use the drop-down menu to choose **Blanket Order** if not already selected.
- **Currency**: the agreed-upon currency to be used for this exchange. If multiple
currencies have been activated in the database, the currency can be changed from the drop-down
menu next to this field.
- **Agreement Validity**: the date range this agreement should be valid for. If this blanket
order should not expire, leave this field blank.
- **Reference**: the source purchase order (PO) that this blanket order is tied to. If this
blanket order should not be tied to any existing |PO|, leave this field blank.
- **Operation Type**: the operation type that should be applied to this order once it is
delivered.
- **Company**: the company assigned to this specific blanket order. By default, this is the
company that the user creating the blanket order is listed under. If the database is not a
multi-company database, this field **cannot** be changed, and defaults to the only company listed
in the database.

Once all relevant fields have been filled out, click **Add a line** to add products under
the **Product** column. Then, in the **Quantity** column, change the quantity of
each product, and set a price in the **Unit Price** column.

**Important:**
When adding products to a new blanket order, the pre-existing prices of products are not
automatically added to the product lines. Instead, the prices **must** be manually assigned, by
changing the value in the **Unit Price** column to an agreed-upon price with the listed
vendor. Otherwise, the price will remain `0`.

Click **Confirm** to save this new purchase agreement.

Once confirmed, the blanket order's stage changes from **Draft** to **Confirmed**,
meaning this agreement can be selected and used when creating new |RfQs|.

**Tip:**
After creating and confirming a blanket order, products, quantities, and prices can still be
edited, added, and removed from the purchase agreement.

## Create a new |RfQ| from the blanket order

After confirming a blanket order, new quotations can be created directly from the blanket order
form. |RfQs| using this form are pre-populated with information based on the rules set in the form.
The total quantities of products ordered through linked |RfQs| are automatically updated in the
**Ordered** field on the agreement.

Additionally, new quotations are automatically linked to this blanket order form, via the
**RFQs/Orders** smart button at the top-right of the form.

To create a new quotation from the blanket order form, click the **New Quotation** button.
This opens a new |RfQ|, that is pre-populated with the correct information, depending on the
settings configured on the blanket order form.

From the new |RfQ| form, click **Send by Email** to compose and send an email to the listed
vendor. Click **Print RFQ** to generate a printable PDF of the quotation; or, once ready,
click **Confirm Order** to confirm the |PO|.

Once the |PO| has been confirmed, click back to the blanket order form (via the breadcrumbs, at the
top of the page). From the blanket order form, there is now one |RfQ| listed in the
**RFQs/Orders** smart button at the top-right of the form. Click the **RFQs/Orders**
smart button to see the |PO| that was just created.

## Replenishment

Once a blanket order is confirmed, a new vendor line is added under the **Purchase** tab of
the products included in the order.

This makes blanket orders useful with automated replenishment, because information about the **Vendor**,
**Price**, and the **Agreement** are referenced on the vendor line. This information
dictates when, where, and at what price the product should be replenished.

**See also:**
Calls for tenders
