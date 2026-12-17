---
title: Pricelists
source_url: https://www.odoo.com/documentation/20.0/applications/sales/sales/products_prices/prices/pricing.html
module: sales
license: CC BY-SA 4.0, (c) Odoo S.A. Source: https://github.com/odoo/documentation
---

# Pricelists

A *pricelist* is a method of dynamic pricing that applies a list of prices (or price rules) that
overrides the sales price on a product's form. This adjustment can be set to apply to all products
sold or tailored to only apply to specific customers, customer groups, sales orders, time periods,
etc., and is useful for creating pricing strategies and optimizing sales margins.

Odoo **Sales** has a useful pricelist feature that can be tailored to fit any unique pricing
strategy. Pricelists suggest certain prices, but they can always be overridden on the sales order.

**See also:**
  - Currencies
  - Prices
  - Subscriptions

## Configuration

To enable pricelists in the Odoo **Sales** app, first navigate to **Sales app > Configuration > Settings**. In the *Pricing* section, enable the checkbox next to the
**Pricelists** feature, and click **Save** to save all changes.

Access the *Pricelists* page by either clicking the **Pricelists**
link (beneath the **Pricelists** feature on the *Settings* page), or navigating to
**Sales app > Products > Pricelists**.

Either option reveals the *Pricelists* page, in which pricelists can be created and modified at any
time.

**Important:**
If there is no specific pricelist configured on a sales quotation, the **Default**
pricelist is applied. The **Default** pricelist is the first pricelist found in
**Sales app > Products > Pricelists** without an assigned **Country Group**. Odoo reads the **Pricelist Name** column from top to bottom to determine the
**Default** pricelist.

**Note:**
The **Selectable** column is only applicable to Odoo **eCommerce**. This option allows
website visitors to choose a pricelist when shopping in the **eCommerce** website.

### Creating and editing pricelists

From the *Pricelists* page, either select the pricelist to edit or click **New** to create a
new pricelist, which reveals a blank pricelist form that can be configured to suit the business's
needs.

1. **Add the name**: Click the blank field at the top of the form and enter the name.
1. **Choose the currency**: Click and select an option from the **Currency** field to use as
a basis for all pricing in the pricelist. This field displays when multiple currencies are enabled in the database.
1. **Select a company** (optional): If working in a multi-company environment, select which company this pricelist should apply
to in the **Company** field. If this field is left blank, the pricelist is automatically
applied to all companies in the database.
1. **Select countries** (optional): To limit the pricelist to certain countries, select the
countries or country groups in the **Country Groups** field. Odoo then applies the
pricelist automatically based on the customer's location.

### Adding price rules

In the *Rules* tab, each line creates specific pricing rules. When the pricelist is used on a sales
order, Odoo applies those rules to calculate the prices. This can be used to create complex pricing
structures, such as progressive discounts when greater quantities of a product are purchased.

To create a new price rule, click **Add a line**, which opens a *Create Pricelist Rules*
pop-up form.

1. **Select and configure the price type**: In the **Apply** field, select one of the
following options to configure how the price is adjusted:

  - Discount: Applies a percentage rate discount based on sales
price or a pricelist.
  - Surcharge: Applies an additional percentage fee based on sales
price, cost, or a pricelist.
  - Fixed Price: Sets a flat sales price per unit.

**Important:**
If a price rule is set for a specific product, and another one for its product category, Odoo
prioritizes the *product* rule and applies it.

1. **Select a category or product** (optional): Choose an option from either the
**Category** or **Product** drop-down menus. If one field is assigned, then the
other field becomes disabled. If left blank, the pricelist rule applies to all products or
categories in the database.

**Important:**
If a product doesn't have an assigned category, then it is not included in the **All categories** option.

1. **Select a recurrence period** (optional): If the price rule is part of a subscription, in the
**Recurring Plan** field drop-down menu, select a recurrence period. The default
selections are **Monthly**, **6 Months**, or **Weekly**. New recurrence
periods can also be created from this field by clicking **Search more** and clicking
**Create New**.
1. **Assign a minimum quantity**: If the price rule is only applied when a specific number of a
product is ordered, enter the amount in the **Minimum Quantity** field. The default
amount is `0`.

**Note:**
For creating price rules for products that come in packs, refer to the
Packaging price rules section.

1. **Optional: Set validity dates**: If the price rule is only valid on specific dates, such as a
limited-time sale, enter the start and end dates in the **Validity** field during which
this pricelist can be applied to quotations.
1. **Configure company settings**: If in Developer Mode, the
*Create Pricelist Rules* pop-up form displays a Company settings section
with additional fields.

Once all configurations are complete, either click **Save & Close** to save the pricelist
rule, or click **Save & New** to immediately create another pricelist rule on a fresh form.

**See also:**
Subscriptions

#### Configuring price rules for packaging

To create a price rule for a pack of products, the package units must be configured on the product
form and a product must be selected in the **Product** field on the price rule. The price
entered for the price rule applies to an individual unit, either the *Sales Price* configured on the
product form or the *Fixed Price* on the price rule, not the package as a whole. Odoo
auto-calculates the package price using the price rule.

To configure a price rule for a product package unit, create a price rule, then configure the **Minimum Quantity** field. The field
defaults to the assigned UoM (Unit of Measure) configured on the selected product. Click the
unlabeled *Units* field, then select one of the packaging options from the drop-down menu.

**Example:**
A can of beer is set to $10, so a six-pack of beer is $60.

#### Configuring a discount

**Important:**
If a pricelist is applied to a sales quotation with the **Apply** field set to
**Discount**, the discount is visible to the customer.

To configure a percentage discount, follow these steps:

1. Select **Discount** for the **Apply** field.
1. Enter the percentage to be discounted in the **Discount** field. A markup can be
configured by using a negative value in this field.
1. Select the base price Odoo uses to calculate the discount percentage. The default is
**sales price**, which refers to the *Sales Price* field on the product form. Click into
the field to select a pricelist or create a new one from the
drop-down menu.
1. Enter a value for the **Round off to** field (optional). This field rounds the price to
the nearest multiple of this value and is applied *after* the discount.
1. Enter a price for the **Add** field (optional). The price is added to the amount (or
subtracted, if negative) calculated with the discount.
1. Enter the minimum amount of margin over the base price in the **Margins** fields
(optional).

#### Configuring a surcharge

**Important:**
If a pricelist is applied to a sales quotation with the **Apply** field set to
**Surcharge**, the surcharge is *not* visible to the customer.

To configure a percentage surcharge, follow these steps:

1. Select **Surcharge** for the **Apply** field.
1. Enter the percentage to be added in the **Surcharge** field.
1. Select the base price option Odoo uses to calculate the surcharge percentage: **Sales Price**, **Cost** (both pulled from the product form), or **Other Pricelist**.
1. Enter a value for the **Round off to** field (optional). This field rounds the price to
the nearest multiple of this value and is applied *after* the surcharge.
1. Enter a price for the **Add** field (optional). The price is added to the amount (or
subtracted, if negative) calculated with the surcharge.
1. Enter the minimum amount of margin over the base price in the **Margins** fields
(optional).

**Tip:**
A negative surcharge becomes a discount. To have prices that end in 9.99, set the
**Round off to** value to `10` and the **Add** to `-0.01`.

#### Configuring a fixed price

To configure a **Fixed Price**, enter the new value in the **Fixed Price** field.
This value overrides the *Sales Price* value on a product form. The **Fixed Price** value is
applied per unit. When applied to a quotation, the *Unit Price* for the order line uses the
**Fixed Price** value.

**Note:**
For a package, the **Fixed Price** field is for an individual unit in the package, not
the package as a whole. Refer to the Packaging fixed price use case as an
example.

#### Company settings

When in Developer Mode, the *Create Pricelist Rules* pop-up form
displays a *Company Settings* section. The section has the following configuration options:

- **Currency**: Assign a currency for the individual price rule.
- **Company**: Assign a company for the individual price rule.

Once all configurations are complete, either click **Save & Close** to save the pricelist
rule, or click **Save & New** to save changes and immediately create another one on a fresh
form.

### Daily rates and members

At the top of the *Pricelists* page, there are two smart buttons: **Daily Rates** and
**Members**:

- **Daily Rates**: Daily Rates allows users to apply price rules to specific days using a
calendar view. This feature allows users to quickly assign price rules for specific days of the
week or seasons.
- **Members**: Members allows users to assign the pricelist to specific contacts or partners
within the database.

#### Create a new daily rate

A date can have more than one daily rate configured on it. For dates with multiple daily rates,
Odoo pricelist logic applies.

To create daily rates for a pricelist, follow these steps:

1. Click the **Daily Rates** smart button.
1. Click on a date or click and drag to select multiple dates on the calendar. To select multiple
non-consecutive dates, press and hold the Ctrl key and click the desired dates.
1. Click **Add** at the top of the calendar.
1. In the pop-up window, configure the price rule for the selected dates.

1. Click **Add** to save the change.

Once a price rule has been added, it appears on the calendar dates showing the price type and
product or category selected. On the pricelist's page, the price rules appear as individual line
items in the *Rules* tab.

To move a price rule to a different date, click and drag the price rule banner to the desired date
on the calendar. To edit or delete a price rule on a specific date:

1. Click the existing price rule on the preferred date.
1. Click **Edit** or **Delete**.

  - Choosing **Edit** opens the price rule pop-up window.
  - Choosing **Delete** triggers a confirmation window; click **Delete** to confirm
the change.

#### Add a member

**Important:**
Members **cannot** be added to the default pricelist in the database. Odoo designates the
pricelist at the top of the *Pricelists* page as the default pricelist for the database.

To add a contact or partner to the pricelist, follow these steps:

1. Click the **Members** smart button.
1. Click **New** to open a blank contact form.
1. In the **Name** field, click and type the name of an existing contact and select it or
create a new one.

Another way to do this is through the customer contact form.

## Pricelist rule logic

Odoo automatically selects a pricelist for a quotation when none has been manually assigned. It
checks the pricelists in the order they appear on the *Pricelists* page, from top to bottom, and
applies the first one whose conditions match the quotation's details.

When multiple pricelist rules apply to the same product on the same pricelist, Odoo determines
priority using this order:

1. Most specific to least specific: More specific
rules take priority over general ones.
1. Minimum quantity (largest first): The higher quantity
thresholds take priority over lower ones.
1. Category order: Manually configured category hierarchy
breaks remaining ties, with the subcategory taking priority over the parent category.
1. Creation date (newest first): The most recently created rule
takes priority if all else is equal.

### 1. Most specific to least specific

A rule on a specific variant always takes priority over a broader rule, so a special price for one
variant overrides a general category discount.

1. **Product variant**: Applies to the selected variant of the product.
1. **Product**: Applies to all variants of a product.
1. **Subcategory**: Applies to all products within the subcategory.
1. **Parent category**: Applies to all products in the parent category.
1. **All products**: Applies to all products within the database.
1. **All categories**: Applies to all products with an assigned category. This doesn't include
uncategorized products.

### 2. Minimum quantity (largest first)

If the product specificity is the same, then rules with a higher minimum quantity take priority over
rules with a lower (or no) minimum. This keeps bulk-pricing rules (e.g., 10 units) from being
overridden by a generic rule that also matches.

### 3. Category order

If rules have the same specificity and same minimum quantity, Odoo uses the manually configured
category hierarchy, meaning the sequence is set on the categories themselves.

### 4. Creation date (newest first)

If everything else is equal, the most recently created rule takes priority. This allows newer rules
to override older ones with identical conditions, which is useful when rules are updated or replaced
without deleting the old ones immediately.

## Customer-specific pricelists

Another way to add a member to a pricelist is through the customer's contact form. When a customer
is added to the database, the *Default* pricelist is automatically applied to the *Pricelist* field
on their contact form. Even if the field is left blank during contact creation, the *Default* pricelist is automatically assigned when that contact form
is opened again.

To assign a specific pricelist to a customer, go to **Sales app > Orders > Customers** and select the customer from the *Customers* page, or click the customer's name on a
sales order.

On the customer's contact form, click the *Sales & Purchase* tab. In the *Sales* section, select a
pricelist using the **Pricelist** field drop-down menu.

When the customer is added to a quotation, the *Pricelist* field is auto-populated based on the
information from their contact form. Users can manually change the pricelist using the *Pricelist*
field on the quotation.

## Price type use cases

- Discount use cases
- Surcharge use cases
- Fixed price use cases

### Discount use cases

The *Discount* price type is used when doing simple discount calculations on a product's sales price
or when using another pricelist as the base value.

#### Seasonal discount pricelist

A retail store holds a yearly summer sale. The sale is 25% off all summer dresses.

Navigate to **Sales app > Products > Pricelists** and select an existing pricelist
or click **New** to create a new one.

On the pricelist form, click **Add a line** to open the *Create Pricelist Rules* pop-up
window.

Configure the form using the following settings:

- **Apply**: Select **Discount**.
- **Category**: Select *Summer dresses* from the drop-down menu.
- **Discount**: Enter `25` and for the **% on** field, leave the default
**sales price**.
- **Validity**: Select **Range** and set the date range from `July 1` to `Aug 31`
from the pop-up calendar.

Click **Save & Close** to add the pricelist rule to the pricelist.

#### 20% discounts with prices rounded up to $9.99

A grocery store is having a flash sale on their chicken products in the butcher section. All the
chicken meat products are on sale for 20% off and rounded to 9.99.

Navigate to **Sales app > Products > Pricelists** and select an existing pricelist
or click **New** to create a new one.

On the *Create Pricelist Rules* pop-up window, follow these settings:

- **Apply**: Select **Discount**.
- **Category**: Select *Meat/Chicken* from the drop-down menu.
- **Discount**: Enter `20` and for the **% on** field, leave the default
**sales price**.
- **Round off to**: Enter `10`.
- **Add**: Enter `-0.01`.

Click **Save & Close** to add the pricelist rule to the pricelist.

### Surcharge use cases

The *Surcharge* price type is another way to add fees to the **Sales Price** or
**Cost** of a product. Using a surcharge price rule is useful for recovering specific,
fluctuating operational costs without permanently raising the **Sales Price** or
**Cost**, or without adjusting prices for months when sales are historically high.

#### Applying a 15% markup on cost

A farmer wants to add a fee on their peaches to cover some unexpected costs for labor. The farmer
adds a 15% markup on the cost of peaches. The wholesale price for a pound of peaches is $4.50 and
the cost is $2.00 per pound.

First, navigate to **Sales app > Products > Pricelists** and select an existing
pricelist or click **New** to create a new one.

On the *Create Pricelist Rules* pop-up window, follow these settings:

- **Apply**: Select **Surcharge**.
- **Product**: Select *Peaches* from the drop-down menu.
- **Surcharge**: Enter `15` and select **Cost** from the **% on** drop-down
menu.
- **Validity**: Select **Range** and select `May 1` to `Dec 30`.

Click **Save & Close** to add the pricelist rule to the pricelist.

Then create a quotation for a pound of peaches and select the desired pricelist from the
**Pricelist** drop-down menu.

**See also:**
Margin

#### Applying a 10% markup on sales price

A shoe store has increased sales targets for the year, and the company has decided to add an
additional 10% to the sales price of their rain boots. The wholesale price for the rain boots is
$40.

Navigate to **Sales app > Products > Pricelists** and select an existing pricelist
or click **New** to create a new one.

On the *Create Pricelist Rules* pop-up window, follow these settings:

- **Apply**: Select **Surcharge**.
- **Product**: Select *Rain boots* from the drop-down menu.
- **Surcharge**: Enter `10` and for the **% on** field, leave the default
**Sales Price**.

Click **Save & Close** to add the pricelist rule to the pricelist.

### Fixed price use cases

The *Fixed Price* price type is useful when applying flat rate pricing. The following are scenarios
where flat rate pricing is applicable:

- Store-wide clearance sales.
- Configuring pricing for different units of packaging.

#### Flat sales price for a subcategory

A sports store is having a sale on all their fishing lures. All the lures are only $9.99 during the
sale.

Navigate to **Sales app > Products > Pricelists** and select an existing pricelist
or click **New** to create a new one.

On the *Create Pricelist Rules* pop-up window, follow these settings:

- **Apply**: Select **Fixed Price**.
- **Category**: Select *Fishing/Lures* from the drop-down menu.
- **Fixed Price**: Enter `9.99`.

Click **Save & Close** to add the pricelist rule to the pricelist.

#### Set different product packaging prices

A wine and liquor store sells beer for $4 per can. Next month, it will sell the beer in three
different packages: four-pack, six-pack, and twelve-pack.

The store intends to offer discounts based on volumetric pricing, with prices for each pack being
the following:

- Four-pack is $12
- Six-pack is $15
- Twelve-pack is $24

Navigate to **Sales app > Products > Pricelists** and select an existing pricelist
or click **New** to create a new one.

On the *Create Pricelist Rules* pop-up window, follow these settings:

- **Apply**: Select **Fixed Price**.
- **Product**: Select *Beer* from the drop-down menu.

To set the packaging:

- **Minimum Quantity**: Select **Pack of 4** from the **Units** drop-down
menu.
- **Fixed Price**: Enter `3`.

Click **Save & New** to add the pricelist rule to the pricelist and start a new one.

For the second pricelist rule, select the same options except for:

- **Minimum Quantity**: Select **Pack of 6** from the **Units** drop-down
menu.
- **Fixed Price**: Enter `2.50`.

Click **Save & New** to add the pricelist rule to the pricelist, and in the last pricelist
rule form, repeat the same options except for:

- **Minimum Quantity**: Select **Pack of 12** from the **Units** drop-down
menu.
- **Fixed Price**: Enter `2`.

Click **Save & Close** to add the pricelist rule to the pricelist. The pricelist should now
have three pricelist rules for all the package types.

**Tip:**
To enable the **Packaging** column in the *Rules* tab, enable it from the    **(filter)** icon.

**See also:**
  - Margin
  - Discounts
