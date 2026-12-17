---
title: Manage vendor bills
source_url: https://www.odoo.com/documentation/20.0/applications/inventory_and_mrp/purchase/manage_deals/manage.html
module: purchase
license: CC BY-SA 4.0, (c) Odoo S.A. Source: https://github.com/odoo/documentation
---

# Manage vendor bills

A *vendor bill* is an invoice received for products and/or services purchased by a company from a
vendor. Vendor bills record payables as they arrive from vendors, and can include amounts owed for
the goods and/or services purchased, sales taxes, freight and delivery charges, and more.

In Odoo, a vendor bill can be created at different points in the purchasing process, depending on
the *bill control* policy selected on the product's settings.

## Bill control policies

To configure a product's bill control policy, navigate to **Purchase app > Products Products**, and click on the desired product to open it. Then, click on the **Purchase** tab.
Under the *Vendor Bills* section, the *Control Policy* field lists two policy options:

- **On ordered quantities**: creates a vendor bill as soon as a purchase order is confirmed.
The products and quantities in the purchase order are used to generate a draft bill.
- **On received quantities**: a bill is only created **after** all (or part) of the total
order has been received. The products and quantities received are used to generate a draft bill.

Once a policy is selected, click **Save** to save the changes.

### 3-way matching

The *3-way matching* policy ensures vendor bills are only paid once all (or some) products in a
purchase order (PO) have been received.

To activate 3-way matching, navigate to **Purchase app > Configuration > Settings**, and scroll to the **Invoicing** section.

Tick the checkbox next to **3-way matching**, and click **Save**.

**Important:**
The **3-way matching** feature is **only** intended to work with the **Bill Control** policy set to **Received quantities**.

## Manage vendor bills in Accounting

Vendor bills can also be created directly from the *Accounting* app, without having to create a
purchase order first.

Navigate to **Accounting app > Vendors > Bills**, and click **New**. Doing
so reveals a blank **Vendor Bill** form.

Add a vendor in the **Vendor** field. Then, in the **Invoice Lines** tab, click
**Add a line** to add products.

Select a product from the drop-down menu in the **Product** field, and enter the quantity to
order in the **Quantity** field.

Select a **Bill Date**, and configure any other necessary information. Finally, click
**Confirm** to confirm the bill.

Once confirmed, click the **Journal Items** tab to view the **Account** journals.
These journals are populated based on the configuration on the corresponding **Vendor** and
**Product** forms.

If necessary, click **Credit Note** to add a credit note to the bill. Additionally, a
**Bill Reference** number can be added.

Once ready, click **Register Payment**, followed by **Create Payment**, to complete
the **Vendor Bill**.

**Tip:**
To link a draft bill to an existing purchase order, click the drop-down menu next to
**Auto-Complete** *before* clicking **Confirm**, and select a |PO| from the menu.

The bill auto-populates with the information from the chosen |PO|.

## Batch billing

Vendor bills can be processed and managed in batches in the *Accounting* app.

Navigate to **Accounting app > Vendors > Bills**. Then, click the
**checkbox** in the top-left corner, beside the **Number** column, under the
**New** button.

This selects all existing vendor bills with a **Status** of **Posted** or
**Draft**.

Click the **Print** button to print the selected invoices or bills.

Click **Register Payment** to create and process payments for multiple vendor bills at once.

**Note:**
Only payments with their **Status** listed as **Posted** can be billed in
batches. Payments in the **Draft** stage **must** be posted before they can be included
in a batch billing.

Clicking **Register Payment** opens a **Register Payment** pop-up window. From the
pop-up window, select the **Journal** the bills should post to, choose a **Payment Date**, and select a **Payment Method**.

There is also the option to **Group Payments** together from this pop-up window, as well. If
this checkbox is ticked, only one payment is created, instead of one per bill. This option only
appears if the *Batch Payments* feature is enabled in the settings of the
**Accounting** app.

Once ready, click the **Create Payment** button. This creates a list of journal entries on a
separate page. The journal entries on this list are all tied to their corresponding vendor bills.

**See also:**
Control bills
