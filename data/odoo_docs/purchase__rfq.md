---
title: Requests for quotation
source_url: https://www.odoo.com/documentation/20.0/applications/inventory_and_mrp/purchase/manage_deals/rfq.html
module: purchase
license: CC BY-SA 4.0, (c) Odoo S.A. Source: https://github.com/odoo/documentation
---

# Requests for quotation

Odoo's requests for quotation (RFQs) feature in the **Purchase** app standardizes ordering products
from multiple vendors with varying prices and delivery times.

|RFQs| are documents companies send to vendors requesting product pricing. In Odoo, once the vendor
approves the |RFQ|, the purchase order (PO) is confirmed to align on lead times and pricing.

## Configuration

### Product

To auto-populate product information and prices on an |RFQ|, configure products by going to
**Purchase app > Products > Products**. Select an existing product, or create a new
one by selecting **New**. Doing so opens the product form, where sales and purchasing data
can be configured.

To configure purchasable products, enable the **Purchase** checkbox under the product name.
Next, go to the *Inventory* tab and enable the **Buy** route.

**Important:**
The *Inventory* tab and routes are only visible if using the Inventory app.

**See also:**
Configure product types and track quantities

### Vendor pricelist

To have the vendor and their price auto-populate on an |RFQ| each time the product is listed, open the *Purchase* tab of the product form and click **Add a line** to enter the information.

**Note:**
Confirming a |PO| does **not** automatically create a vendor pricelist line. When a vendor has no
pricelist for the product, the |RFQ| uses the price, discount, and lead time from that vendor's
most recently confirmed |PO| line.

Default columns include **Quantity**, **Unit Price**, and **Delivery Lead Time**, but other columns, like **Vendor Product Code** or **Discount (%)**, can also
be enabled.

To enable or disable columns, click the **(additional options)**
icon on the right side of the header row to reveal a drop-down menu of additional columns that can
be added (or removed) from the *Purchase* tab.

**Note:**
Alternatively, prices and delivery lead times for existing products can be added by going to
**Purchase app > Configuration > Vendor Pricelists**. Click **New** in
the top-left corner. In the **Vendor** section of the pricelist form that appears, add
the product information as it pertains to the vendor.

**See also:**
Pricelist

### Optional: Group |RFQs| by vendor

With automatic replenishment methods, Odoo
creates separate |RFQs| for each purchasing need. Alternatively, users may configure Odoo to
automatically consolidate multiple separate purchases into a single |RFQ| for a specific vendor.
This feature reduces the volume of smaller or unrelated purchase requests for the same vendor.

**Note:**
This feature does **not** group |RFQs| that are manually created.

To configure grouping options, navigate to **Purchase app > Orders > Vendors** or
**Contacts app**, then open a vendor's contact form. In the contact form, open the
*Sales & Purchase* tab.

In the *Purchase* section of the tab, the **Group RFQ** field provides the following options
to group |RFQs| based on their expected arrival:

- **On Order** (default): Replenishment needs are grouped by their originating demand. Needs
linked to the same order (e.g., a sales order generated using MTO) are grouped in the same |RFQ|. Needs
without an originating order (e.g., from reordering rules) are grouped in separate
|RFQs|.
- **Daily**: All replenishment needs with the same expected arrival date are grouped in the
same |RFQ|.
- **Weekly**: All replenishment needs are grouped by their expected arrival week. Set the
specific day in the **On** field to group all needs arriving on that day in the same
|RFQ|.
- **Always**: All replenishment needs are grouped in the same |RFQ|, regardless of their
originating demands or expected arrival date.

**Note:**
Needs are always grouped in separate |RFQs| when either of the following is true:

  - They are received in different warehouses or use different currencies.
  - They originate from dropship orders.

## Order products

With products and prices configured, follow these steps to create and send |RFQs| to make purchases
for the company.

### |RFQ| dashboard

To get started, navigate to **Purchase app > Orders > Requests for Quotation**.

The **Requests for Quotation** dashboard displays an overview of the company's |RFQs|,
|POs|, and their status. The top of the screen breaks down all |RFQs| in the company, as well as
individual ones (where the user is the buyer) with a summary of their status.

The top-right corner also provides a report of the company's recent purchases by total value, lead
times, and number of |RFQs| sent.

Additionally, the dashboard includes buttons for:

- **RFQ Sent**: orders in the |RFQ| stage that have been sent to the vendor.
- **Late RFQ**: |RFQs| or |POs| where the **Order Deadline** has passed.
- **Not Acknowledged**: |RFQs| or |POs| where the vendor has not responded.
- **Late Receipt**: |RFQs| or |POs| where the **Expected Arrival** has passed.

In addition to view options, the **Requests for Quotation** dashboard provides
**Filters** and **Group By** options, accessible via the search bar drop-down menu.

**See also:**
Search

### Create a new |RFQ|

To create a new |RFQ|, click the **New** button on the top-left corner of the
**Requests for Quotation** dashboard to reveal a new |PO| form.

Start by assigning a **Vendor**.

The **Vendor Reference** field points to the sales and delivery order numbers sent by the
vendor. This comes in handy once products are received, and the |PO| needs to be matched to the
delivery order.

**Note:**
When a **Vendor Reference** is added to a |PO|, it is later added to the
**Source Document** field on the *Receipt* for the |PO|.

With the Purchase Agreements feature activated, the **Agreement**
field appears, referring to long-term purchase agreements on recurring orders with set pricing. To
view and configure blanket orders, head to **Purchase app > Orders > Purchase Agreements**.

**Important:**
The **Purchase agreements** view only appears if the **Blanket Order** setting is
enabled. To do so, navigate to **Purchase app > Configuration > Settings**, then
enable the **Blanket Orders** checkbox.

Next, configure an **Order Deadline**, which is the date by which the vendor must confirm
their agreement to supply the products.

**Note:**
After the **Order Deadline** is exceeded, the |RFQ| is marked as late, but the products
can still be ordered.

**Expected Arrival** is automatically calculated based on the **Order Deadline** and
vendor lead time. Enable the **Ask confirmation** checkbox to ask the vendor to confirm the
shipping date by email.

With the Storage Locations feature activated, the
**Deliver to** field appears, which specifies which warehouse operation (set in the
**Inventory** app) is used to receive the shipment.

Select the receiving warehouse address here, or select **Dropship** to indicate that this
order is to be shipped directly to the end customer. When **Dropship** is selected, the
**Dropship address** field is enabled. Contact names auto-populate here from the
**Contacts** app.

**Important:**
The **Dropship** options only appear if the **Dropshipping** setting is enabled
in the **Inventory** app. To do so, navigate to **Inventory app > Configuration > Settings**, then enable the **Dropshipping** checkbox.

**Tip:**
To create |RFQs| using different currencies, each currency needs to be enabled in the
**Invoicing** app settings. See Currencies to
learn more.

#### Products tab

In the *Products* tab, add the products to be ordered. Click **Add a product**, and type in
the product name, or select the item from the drop-down menu.

To create a new product and add it, type the new product name in the **Product** column,
select **Create [product name]** from the resulting drop-down menu and manually add the unit
price. Alternatively, select **Create and edit...** to be taken to the product form for that
new item.

**Catalog** can also be selected to navigate to a product menu from the chosen vendor. From
here, products can be added to the cart.

**Note:**
To make adjustments to products and prices, access the product form by clicking the
**(right arrow)** icon that becomes available upon hovering over
the **Product** name.

### Send the |RFQ|

Clicking **Send by Email** reveals a **Compose Email** pop-up window, with a
**Purchase: Request for Quotation** template loaded, ready to send to the vendor's email
address (configured in the **Contacts** app).

After crafting the desired message, click **Send**. Once sent, the |RFQ| moves to the
**RFQ Sent** stage.

Clicking **Print RFQ** downloads a PDF of the |RFQ|.

**See also:**
Contacts

### Confirm order

Clicking **Confirm Order** directly transforms the |RFQ| into an active |PO|.

**Tip:**
Odoo tracks communications on each order through the chatter of the |PO| form. This shows the
emails sent between the user and the contact, as well as any internal notes and activities.
Messages, notes, and activities can also be logged on the chatter.

Once an |RFQ| is confirmed, it creates a |PO|.

On the new |PO|, the **Order Deadline** field changes to **Confirmation Date**,
which displays the date and time the user confirmed the order.

Depending on the user's chosen configuration in the **Purchase** app settings, a *vendor bill* is
created once products have been ordered or received. For more information, refer to the
documentation on managing vendor bills.

**Note:**
After an order is placed, clicking **Receive Products** records the reception of new
products into the database.

**Note:**
With the **Inventory** app installed, confirming a |PO| automatically creates a receipt document,
with the product information and expected arrival dates automatically populated.

**See also:**
Manage
