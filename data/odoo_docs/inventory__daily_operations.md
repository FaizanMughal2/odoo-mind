---
title: Inbound and outbound flows
source_url: https://www.odoo.com/documentation/20.0/applications/inventory_and_mrp/inventory/shipping_receiving/daily_operations.html
module: inventory
license: CC BY-SA 4.0, (c) Odoo S.A. Source: https://github.com/odoo/documentation
---

# Inbound and outbound flows

Configuring inbound and outbound flows in Odoo is key to optimizing efficiency, traceability, and
cost. Warehouse managers must balance speed and control, choosing between a streamlined process or
added checkpoints.

Odoo offers one-step, two-step, and three-step flows, with more steps providing greater control but
increasing operations. The best setup depends on quality checks, packaging, and warehouse size.

This guide helps businesses determine the most suitable configuration.

## One-step flow

The *one-step inventory flow* is the simplest option, with minimal handling steps and the least
traceability. In this setup, products move directly from vendors to stock or from stock to
customers, with Odoo only tracking when items enter or leave the warehouse. This makes it ideal for
businesses with high-volume, low-risk products or fast-moving operations where additional validation
steps are not necessary.

- **Receiving**: Products go directly into stock.
- **Shipping**: Products ship directly from stock.
- **Best for**: Small warehouses, low stock levels, and non-perishable items, where minimal
processing is needed before products are stored or shipped.

**See also:**
Receipts delivery one step

## Two-step flow

A *two-step flow* adds an input or output area for processing products before storage or shipment.
Incoming goods can be unboxed and inspected before shelving, while outgoing shipments are sorted and
consolidated before dispatch. This setup improves efficiency by assigning storage teams to picking
and stocking, while dedicated teams handle unboxing, (possibly) packing, and final verification to
reduce order fulfillment errors.

- **Receiving**: Products move to an *input* area before being transferred into stock.

- Until transferred, received products are not automatically reserved for manufacturing, shipping,
or other operations.

- **Shipping**: Products move to an *output* before shipping to allow for sorting or consolidation.
- **Best for**: Large warehouses, high stock levels, bulky items, and workflows that separate
receiving from storage to improve organization and efficiency.

**See also:**
Receipts delivery two steps

## Three-step flow

A three-step flow builds on the two-step process by adding a quality check and packing area,
enforcing stricter processes and improving oversight.

**Important:**
While this setup enhances process control, separating picking and packing requires validation at
each step. If the same person handles both, it may cause redundancy and slow operations.

Quality checks and packing **do not** require a three-step flow. To quality check outside of this
flow:

  - Enable quality control points
separately
  - Perform manual quality checks

Activate the Packages feature to package
outside of the three-step flow.

- **Receiving**: Products follow a structured process: *input area* → *quality control* → *stock*.
- **Shipping**: Products are *picked*, *packed*, and then *shipped*, ensuring proper handling and
organization.
- **Best for**: Very large warehouses with strict quality control requirements, dedicated picking
and packing workflows, and a need for clear traceability across multiple handling stages. Suitable
when multiple teams manage different steps before products are stocked or shipped.

**See also:**
  - Receipts three steps
  - Delivery three steps

## Add-ons

To optimize each flow, Odoo provides additional features that can enhance the process.

### Storage

To organize and store products efficiently, use:

### Delivery

Tailor the outgoing shipment process to fit the business needs. Picking methods and removal
strategies control how products are reserved for orders, while dropshipping determines how they
move. Configuring these options in Odoo ensures visibility into product movement and confirms that
items reach customers efficiently.

### Customization

Odoo's flexible framework enables businesses to tailor workflows to match specific operational
needs.
