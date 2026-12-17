---
title: Lot numbers
source_url: https://www.odoo.com/documentation/20.0/applications/inventory_and_mrp/inventory/product_management/product_tracking/lots.html
module: inventory
license: CC BY-SA 4.0, (c) Odoo S.A. Source: https://github.com/odoo/documentation
---

# Lot numbers

*Lots* are one of the two ways to identify and track products in Odoo. They typically represent a
specific batch of products that were received, stored, shipped, or manufactured in-house.

Manufacturers assign lot numbers to groups of products sharing common properties, facilitating
end-to-end traceability through their lifecycles.

Lots are useful for managing large quantities of manufactured or received products, aiding in
tracing items back to their group, particularly for product recalls or expiration dates.

**See also:**
Serial numbers

## Enable lots & serial numbers

To track products using lots, enable the *Lots & Serial Numbers* feature. Go to the
**Inventory app > Configuration > Settings**, scroll down to the
**Traceability** section, and select the checkbox next to **Lots & Serial Numbers**.
Then, click **Save**.

**See also:**
  - Tracking expiration dates
  - Print GS1 barcodes for lots and serial numbers

## Track by lots

Once the **Lots & Serial Numbers** feature is activated, configure individual products to be
tracked using lots. To do this, go to **Inventory app > Products > Products**, and
choose a product to configure.

On the product form, open the **General Information** tab. In the **Tracking**
field, select **By Lots** from the drop-down menu. After the product form is saved, new or
existing lot numbers can be assigned to newly received or manufactured batches of this product.

**See also:**
Expiration dates

**Important:**
If a product has stock on-hand prior to activating tracking by lots or serial numbers, a warning
message appears. Use an inventory adjustment to assign lot numbers to existing
products in stock.

## Assigning lots for shipping and receiving

Assign new lot numbers to incoming goods on the
receipt form. When shipping outgoing goods, select products with specific lot numbers on
the delivery order form.

### Assigning on receipts

Assigning new or existing lot numbers to incoming goods can be done directly on receipts.

To begin, go to the **Purchase** app to create and confirm a |PO| for products tracked by lot numbers. Then, click the
**Receipt** smart button that appears at the top of the page to navigate to the warehouse
receipt form.

**Note:**
Alternatively, navigate to an existing receipt by going to the **Inventory** app,
clicking the **Receipts** Kanban card, and choosing the desired receipt.

**Important:**
Clicking **Validate** before assigning a lot number triggers an error, indicating that a
lot number **must** be assigned before validating the receipt.

On the product line in the **Operations** tab, select the **Details** link to the
right of the product that is tracked by lot numbers.

Doing so opens the *Detailed Operations* pop-up window, where the **Lot/Serial Number** and
**Quantity** are assigned.

Lot numbers can be assigned in two ways: **manually** and **importing**.

#### Manual assignment

To manually assign lot numbers, click **Add a line**. Input the **Lot/Serial Number** and **Quantity**.

**Note:**
To assign multiple lot numbers, or store to multiple locations, click **Add a line**, and
type a new **Lot/Serial Number** for additional quantities. Repeat until the total in the
**Quantity** column matches the **Demand** at the top.

#### Assignment by import

In the *Detailed Operations* pop-up window, click **Import Serials/Lots**, then paste the
bulk lot numbers in the **Lots/Serial numbers** field.

Select the **Keep current lines** checkbox to generate *additional* lot numbers in the
*Detailed Operations* pop-up window. To replace the lot numbers in the list, leave the
**Keep current lines** option unchecked.

Finally, click **Generate**.

For products tracked by lots, be sure to update the **Quantity** field in the *Detailed
Operations* window until the total in the column matches the **Demand** at the top.

Once all product quantities have been assigned a lot number, click **Save** to close the
pop-up window. Then, click **Validate** on the receipt form.

**See also:**
Traceability report for lot numbers

### Assigning on delivery orders

Odoo makes it possible to specify which lot numbers for a product are chosen for outgoing shipment
on a delivery order form.

To begin, create or select an existing quotation from the **Sales** app. After
confirming the |SO|, the **Delivery** smart button becomes available. Click the
**Delivery** smart button to view the warehouse receipt form for that specific |SO|.

**Note:**
Alternatively, navigate to delivery orders by going to the **Inventory** app, and
clicking the **Delivery Orders** kanban card.

Clicking the **Delivery** smart button opens the delivery order form, where lot numbers are
picked for delivery. In the **Operations** tab, click the **Details** link to the
side of the product that is tracked by lot numbers. Clicking that icon opens a *Detailed Operations*
pop-up window.

In the pop-up window, the chosen lot number and its storage location is displayed in the
**Pick From** column, with the with the full **Quantity** taken from that specific
lot (if there is enough stock in that particular lot).

If there is insufficient stock in that lot, or if partial quantities of the **Demand**
should be taken from multiple lots, change the **Quantity** directly.

**Note:**
The lot automatically chosen for delivery orders varies, depending on the selected removal
strategy (FIFO (First In, First Out), LIFO (Last In, First Out), or FEFO
(First Expiry, First Out)). It also depends on the ordered quantity, and whether the lot's
on-hand quantity is enough to fulfill the order.

**See also:**
Removal strategies

Repeat the above steps to select enough lots to fulfill the **Demand**, then click
**Save** to close the pop-up window. Finally, click the **Validate** button on the
|DO| to deliver the products.

**See also:**
Traceability report for lot numbers

## Lot management

Manage and view existing lot numbers for products on the **Lots/Serial Numbers** page by
going to **Inventory app > Products > Lots/Serial Numbers**.

Sort this list by product by clicking in the **Search** field, then selecting
**Group By > Product**. Selecting the drop-down menu for each product displays the
existing lot numbers. Select a lot number to modify or add details linked to the lot. Lot numbers can also be created from this page by clicking the **New**
button.

### Modify lot

Clicking a lot from the *Lots/Serial Numbers* page reveals a separate page where additional
information can be provided about the lot.

**Tip:**
After the **Product** field is completed, Odoo automatically generates a new
**Lot/Serial Number** to follow the most recent number. However, it can be edited by
clicking the line under the **Lot/Serial Number** field and changing the generated number
to the desired number.

On the lot number form, the following fields can be modified:

- **Lot/Serial Number**: change the lot number linked to the **Product**
- **Internal Reference**: records an alternative lot/serial number used within the warehouse
that differs from the one used by the supplier manufacturer.
- **Company**: specify the company where the lot number is available.
- **Description**: add extra details about the lot or serial number in this text field.

**Important:**
On existing lots, the **Product** and **On Hand Quantity** fields **cannot** be
modified, as the lot numbers are linked with existing stock moves.

**See also:**
Set expiration dates for lots

#### Add property

To add custom fields to lots for enhanced traceability, add properties from a lot number form. Click
the **(cog)** icon at the top-left of the page, then select **Edit Properties** from the drop-down menu.

Name and configure the new field. Once finished,
enter the property value in the new field.

**Example:**
The new property, `Wood type`, is added. The value is recorded as `Cherry wood`.

Continue adding properties by clicking the **Add Property** link on the
product form.

Be sure to save the properties by clicking **Save Properties** in the
**(cog)** menu.

**See also:**
Configuring custom properties

### Reserve lot number for a product

To create a lot number for a product, begin by going to **Inventory app > Products > Lots/Serial Numbers**, and click **New**.

Select a **Product** to which the new lot number will be assigned.

The **Lot/Serial Number** field automatically populates with the next available lot number.

**Important:**
Creating a lot number reserves it for a product but **does not** assign it. To assign lot
numbers, refer to the section on assigning lot numbers on receipts.

**Tip:**
While Odoo automatically generates a new **Lot/Serial Number** to follow the most recent
number, it can be edited and changed to any desired number, by clicking the line under the
**Lot/Serial Number** field on the lot form, and changing the generated number.

**Example:**
The lot number, `000001`, is created for the product, `Cable Management Box`.

After a new lot number has been created, saved, and assigned to the desired product, the lot number
is saved as an existing lot number linked to the product, and can be selected when assigning lot numbers to products on a receipt.

## Manage lots for different operations types

By default, new lots can only be created when receiving products, and existing lot numbers cannot
be used. For sales orders, only existing lot numbers can be utilized, and new ones cannot be created
on the delivery order.

To change the ability to use new (or existing) lot numbers on any operation type, go to the
**Inventory app > Configuration > Operations Types**, and select the desired
operation type.

On the operation type form, under the **Lots/Serial Numbers** section, select the
**Create New** checkbox to enable new lot numbers to be created during this operation type.
Choose **Use Existing ones** if only existing lot numbers can be selected.

**Tip:**
For inter-warehouse transfers involving products tracked by lots, it can be useful to enable the
**Use Existing Lots/Serial Numbers** option for warehouse receipts.

## Display lots on delivery slips

When selling products tracked with lots, it is possible to include the lot numbers on the delivery
slips sent to customers. This can be helpful to customers in cases where lot numbers are needed,
such as filing an RMA or repair request, or registering the product.

To include lot numbers on delivery slips, open the **Inventory** app, and navigate to
**Configuration > Settings**. Scroll down to the **Traceability** section,
select the **Display Lots & Serial Numbers on Delivery Slips** checkbox, and click
**Save**.

After enabling the **Display Lots & Serial Numbers on Delivery Slips** setting, lot numbers
are listed on delivery slips for products tracked by lots, once the delivery order is validated.

To view lot numbers on delivery orders and delivery slips, navigate to the
**Inventory** app, click on **Delivery Orders**, and select an order containing
a product tracked using lots.

To view the lot numbers of products included in the order, make sure the **Operations** tab
is selected, then click the **(adjust)** button to the right of
the tab. Ensure that the **Serial Numbers** checkbox is selected, which causes a
**Serial Numbers** column to appear. The lot numbers for each product included in the order
are displayed in this column.

When the order is ready to be processed, click **Validate** to confirm the delivery and add
product information to the delivery slip.

At the top of the order's form, click the **(Actions)** button, and select
**Print > Delivery Slip**. The delivery slip is then downloaded. Open the delivery
slip using the device's browser or file manager. Lot numbers are listed next to their respective
products in the **Lot/Serial Number** column.

## Traceability

Manufacturers and companies can refer to traceability reports to see the entire lifecycle of a
product: where it came from, when it arrived, where it was stored, who it went to (and when).

To see the full traceability of a product, or group by lots, go to the **Inventory app > Products > Lots/Serial Numbers**. Doing so reveals the **Lots/Serial Numbers**
dashboard.

From here, products with lot numbers assigned to them are listed and show the lot numbers those
products have assigned to them.

To group by lots, begin by removing any filters in the **Search** bar. Then, click in the
field to open a drop-down menu of **Filters**, **Group By** options, and
**Favorites**. Under the **Group By** section, click the **Custom Group**
option, then select **Lot/Serial Number** from the drop-down menu.

Doing so reorganizes all the records on the page to display all existing lots and serial numbers,
and can be expanded to show all quantities of products with that assigned number.

### Traceability report

To view a full stock moves report for a lot number, select the lot number line from the
**Lots/Serial Number** dashboard. On the lot number form, click the **Traceability**
smart button.

**See also:**
Product tracking
