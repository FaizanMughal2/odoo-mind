---
title: Import vendor pricelist
source_url: https://www.odoo.com/documentation/20.0/applications/inventory_and_mrp/purchase/products/pricelist.html
module: purchase
license: CC BY-SA 4.0, (c) Odoo S.A. Source: https://github.com/odoo/documentation
---

# Import vendor pricelist

In the **Purchase** app, users can add vendor pricelists to products to automatically populate
requests for quotation (RfQs) or purchase orders (POs) with their unit price, quantity, and lead
time.

Vendor pricelists can be added individually on the product
form, or imported in bulk, via an XLSX or CSV file.

**Important:**
Please review this import guide before uploading
vendor pricelists.

## On product form

To manually add the vendor price on the product form, go to the **Purchase app > Products > Products**, and click the desired product.

**Tip:**
Product forms are accessible from multiple apps, such as **Sales**, **Inventory**, and
**Manufacturing**.

In the *Purchase* tab of the product form, enter the **Vendor**, **Unit Price**, and
**Quantity** of the product to auto-populate this information on an |RfQ|.

**Note:**
Confirming a |PO| does **not** automatically create a vendor pricelist line. When a vendor has no
pricelist for the product, the |RfQ| uses the price, discount, and lead time from that vendor's
most recently confirmed |PO| line.

**Tip:**
To compare the last prices each vendor charged, click the    **(Purchased)** smart button on the product form, or **Price Comparison** smart button on a |PO| (if applicable). Records are grouped by product, then by
vendor.

**See also:**
Vendor pricelist on product form

## Import vendor pricelist

To import vendor pricelists, ensure the XLSX or CSV file is accurately completed. The best way to
obtain a correctly formatted template, including product names, references, and vendor details, is
to first export a pricelist from the database.

Modify the exported file as needed, then import it back into the Odoo database.

### Export pricelist

To export a pricelist, go to **Purchase app > Configuration > Vendor Pricelists**.

On the page, select the checkboxes for the desired vendor pricelists. Then, click the **Actions** button that appears, and choose **Export** from the
drop-down menu.

In the resulting pop-up window, fields from the *Fields to export* section are included in the
exported file. To add more fields, find the desired field in the *Available fields* section, and
click the **(plus)** icon next to the field.

**Note:**
Toggle the **Updatable fields only** option to filter the *Available
fields* to modifiable fields only. Refer to the section on the External ID field.

For details on commonly-used fields for importing vendor pricelists, see the Common fields section.

Select the desired export **Format**: **Excel Workbook (.xlsx)** or **Plain Text (csv)**.

Finally, click **Export**.

**Tip:**
To save the current list of *Fields to export* as a template, click the    **(Save as export template)**. In the resulting text field, set the template name, then
click **(save)** to save or **(cancel)** to
cancel.

**Note:**
With developer mode turned on, the column names of the exported file
display the *field name* with the *technical name* in parenthesis.

**Example:**

#### External ID

An *External ID* is a unique identifier used to update existing vendor pricelists. Without it,
imported records create new entries instead of updating existing ones. Including this field in the
XLSX or CSV indicates the line replaces an existing vendor pricelist in the Odoo database.

With the **Updatable fields only** option toggled, select the
**External ID** field from the list of *Available fields*. Exporting the data creates a file
with an additional column containing the external ID.

**Example:**

#### Common fields

Below is a list of commonly-used fields when importing vendor pricelists:

  * - Field name
  - Used for
  - Field in Odoo database
  - Technical name of field
  * - Vendor
  - The only required field for creating a vendor pricelist record. This field specifies the
vendor associated with the product.
  - **Vendor** field in the vendor pricelist of the product form.
  - `partner_id`
  * - Product Template
  - The Odoo product the vendor pricelist entry is related to.
  - **Product** field in the vendor pricelist.
  - `product_tmpl_id`
  * - Quantity
  - The minimum quantity required to receive the product at the specified price.
  - **Quantity** field in the vendor pricelist. (If not visible, enable it by clicking
the **(adjust)** icon, and tick the **Quantity**
checkbox)
  - `min_qty`
  * - Unit Price
  - The purchase price for the product from the vendor.
  - **Price** field in the vendor pricelist.
  - `price`
  * - Lead Time
  - Number of days before receiving the
product after confirming a purchase order.
  - **Lead Time** field on the vendor pricelist.
  - `delay`
  * - Sequence
  - Defines the order of vendors in the pricelist when multiple vendors are available. For
example, if `Azure Interior` is listed first and Wood Corner second, their sequences would be
`1` and `2`.
  - N/A
  - `sequence`
  * - Company
  - Name of company the product belongs to.
  - **Company** field in the vendor pricelist.
  - `company_id`
  * - External ID
  - Unique ID of a record used to update existing vendor pricelists.
  - N/A
  - `id`

### Import records

With a template downloaded, fill out the XLSX or CSV file with the necessary information. After
inputting everything, import the file back into the Odoo database, by going to
**Purchase app > Configuration > Vendor Pricelists**.

On the page, click the **(Actions)** icon, then select **Import**.

On the page, click **Upload**, and select the XLSX or CSV file. Verify the **File Column** and **Odoo Field** fields are correct, then click **Import**.

**See also:**
  - Export import data
  - Common fields

#### Formatting import file

To understand how to format import files for vendor pricelists, consider the following example.

- `Storage Box` (**Reference**: `E-COM08`) is sold by `Wood Corner` for `$10`.
- `Large Desk` (**Reference**: `E-COM09`) has no records in the vendor pricelist.

An import file is created to do the following:

- Update the price for `Wood Corner` from `$10` to `$13`.
- Add pricelist for `Storage Box`: the vendor, `Ready Mat` intends to sell the product for `$14`.
- Add pricelist for `Large Desk`: vendor is `Wood Corner`, price is `$1299`.
- Add pricelist for `Large Desk`: vendor is `Azure Interior`, price is `$1399`.

  * - id
  - company_id
  - delay
  - price
  - product_tmpl_id
  - sequence
  - partner_id
  * - product.product_supplierinfo_3
  - My Company (San Francisco)
  - 3
  - 13.00
  - [E-COM08] Storage Box
  - 4
  - Wood Corner
  * -
  - My Company (San Francisco)
  - 3
  - 14.00
  - [E-COM08] Storage Box
  - 5
  - Ready Mat
  * -
  - My Company (San Francisco)
  - 2
  - 1299.00
  - [E-COM09] Large Desk
  - 6
  - Wood Corner
  * -
  - My Company (San Francisco)
  - 4
  - 1399.00
  - [E-COM09] Large Desk
  - 7
  - Azure Interior

**Note:**
Download the sample files for reference:

  - Sample XLSX import file
  - Sample CSV import file
