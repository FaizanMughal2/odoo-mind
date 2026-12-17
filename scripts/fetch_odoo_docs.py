"""Convert a curated set of pages from the public Odoo documentation into Markdown.

The Odoo documentation (https://github.com/odoo/documentation) is licensed under
CC BY-SA 4.0. Every generated file keeps its source URL and the license in a header.

Usage:
    git clone --depth 1 --filter=blob:none --sparse -b 20.0 \
        https://github.com/odoo/documentation.git <src>
    cd <src> && git sparse-checkout set content/applications/sales \
        content/applications/inventory_and_mrp content/applications/finance/accounting
    python scripts/fetch_odoo_docs.py <src>

The conversion is a pragmatic RST -> Markdown pass aimed at retrieval quality,
not pixel-perfect rendering: images, toctrees and other layout-only directives are dropped.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ODOO_VERSION = "20.0"
BASE_URL = f"https://www.odoo.com/documentation/{ODOO_VERSION}/applications/"
LICENSE = "CC BY-SA 4.0, (c) Odoo S.A. Source: https://github.com/odoo/documentation"
OUT_DIR = Path(__file__).resolve().parent.parent / "data" / "odoo_docs"

# (module tag, path relative to content/applications, without .rst)
PAGES: list[tuple[str, str]] = [
    # Sales
    ("sales", "sales/sales/sales_quotations/create_quotations"),
    ("sales", "sales/sales/sales_quotations/quote_template"),
    ("sales", "sales/sales/sales_quotations/optional_products"),
    ("sales", "sales/sales/sales_quotations/get_signature_to_validate"),
    ("sales", "sales/sales/sales_quotations/get_paid_to_validate"),
    ("sales", "sales/sales/sales_quotations/margin"),
    ("sales", "sales/sales/invoicing/invoicing_policy"),
    ("sales", "sales/sales/invoicing/down_payment"),
    ("sales", "sales/sales/invoicing/proforma"),
    ("sales", "sales/sales/products_prices/prices/pricing"),
    ("sales", "sales/sales/products_prices/prices/discounts"),
    ("sales", "sales/sales/products_prices/returns"),
    ("sales", "sales/sales/products_prices/products/variants"),
    ("sales", "sales/sales/products_prices/products/import"),
    ("sales", "essentials/contacts"),
    # Purchase
    ("purchase", "inventory_and_mrp/purchase/manage_deals/rfq"),
    ("purchase", "inventory_and_mrp/purchase/manage_deals/manage"),
    ("purchase", "inventory_and_mrp/purchase/manage_deals/control_bills"),
    ("purchase", "inventory_and_mrp/purchase/manage_deals/blanket_orders"),
    ("purchase", "inventory_and_mrp/purchase/manage_deals/calls_for_tenders"),
    ("purchase", "inventory_and_mrp/purchase/manage_deals/purchase_templates"),
    ("purchase", "inventory_and_mrp/purchase/products/reordering"),
    ("purchase", "inventory_and_mrp/purchase/products/pricelist"),
    ("purchase", "inventory_and_mrp/purchase/advanced/analyze"),
    ("purchase", "inventory_and_mrp/purchase/advanced/purchase_dashboard"),
    # Inventory
    ("inventory", "inventory_and_mrp/inventory/product_management/configure"),
    ("inventory", "inventory_and_mrp/inventory/shipping_receiving/daily_operations"),
    ("inventory", "inventory_and_mrp/inventory/shipping_receiving/daily_operations/receipts_delivery_one_step"),
    ("inventory", "inventory_and_mrp/inventory/shipping_receiving/daily_operations/receipts_delivery_two_steps"),
    ("inventory", "inventory_and_mrp/inventory/shipping_receiving/daily_operations/receipts_three_steps"),
    ("inventory", "inventory_and_mrp/inventory/shipping_receiving/daily_operations/delivery_three_steps"),
    ("inventory", "inventory_and_mrp/inventory/shipping_receiving/daily_operations/dropshipping"),
    ("inventory", "inventory_and_mrp/inventory/shipping_receiving/daily_operations/use_routes"),
    ("inventory", "inventory_and_mrp/inventory/shipping_receiving/daily_operations/putaway"),
    ("inventory", "inventory_and_mrp/inventory/shipping_receiving/reservation_methods"),
    ("inventory", "inventory_and_mrp/inventory/shipping_receiving/removal_strategies"),
    ("inventory", "inventory_and_mrp/inventory/warehouses_storage/inventory_management/count_products"),
    ("inventory", "inventory_and_mrp/inventory/warehouses_storage/inventory_management/cycle_counts"),
    ("inventory", "inventory_and_mrp/inventory/warehouses_storage/inventory_management/scrap_inventory"),
    ("inventory", "inventory_and_mrp/inventory/warehouses_storage/inventory_management/use_locations"),
    ("inventory", "inventory_and_mrp/inventory/warehouses_storage/inventory_management/warehouses"),
    ("inventory", "inventory_and_mrp/inventory/warehouses_storage/replenishment/reordering_rules"),
    ("inventory", "inventory_and_mrp/inventory/warehouses_storage/replenishment/mto"),
    ("inventory", "inventory_and_mrp/inventory/product_management/product_tracking/lots"),
    ("inventory", "inventory_and_mrp/inventory/product_management/product_tracking/serial_numbers"),
    ("inventory", "inventory_and_mrp/inventory/product_management/configure/type"),
    ("inventory", "inventory_and_mrp/inventory/product_management/configure/uom"),
    ("inventory", "inventory_and_mrp/inventory/inventory_valuation/landed_costs"),
    # Accounting
    ("accounting", "finance/accounting"),
    ("accounting", "finance/accounting/customer_invoices"),
    ("accounting", "finance/accounting/customer_invoices/credit_notes"),
    ("accounting", "finance/accounting/customer_invoices/payment_terms"),
    ("accounting", "finance/accounting/customer_invoices/cash_discounts"),
    ("accounting", "finance/accounting/vendor_bills"),
    ("accounting", "finance/accounting/vendor_bills/invoice_digitization"),
    ("accounting", "finance/accounting/payments"),
    ("accounting", "finance/accounting/payments/batch"),
    ("accounting", "finance/accounting/payments/follow_up"),
    ("accounting", "finance/accounting/bank/reconciliation"),
    ("accounting", "finance/accounting/get_started/cheat_sheet"),
    ("accounting", "finance/accounting/get_started/chart_of_accounts"),
    ("accounting", "finance/accounting/get_started/journals"),
    ("accounting", "finance/accounting/get_started/multi_currency"),
    ("accounting", "finance/accounting/taxes"),
    ("accounting", "finance/accounting/taxes/fiscal_positions"),
    ("accounting", "finance/accounting/reporting/year_end"),
    # CRM
    ("crm", "sales/crm/acquire_leads/convert"),
    ("crm", "sales/crm/acquire_leads/opportunities_form"),
    ("crm", "sales/crm/acquire_leads/send_quotes"),
    ("crm", "sales/crm/acquire_leads/email_manual"),
    ("crm", "sales/crm/acquire_leads/lead_mining"),
    ("crm", "sales/crm/optimize/utilize_activities"),
    ("crm", "sales/crm/pipeline/lost_opportunities"),
    ("crm", "sales/crm/pipeline/manage_sales_teams"),
    ("crm", "sales/crm/pipeline/merge_similar"),
    ("crm", "sales/crm/track_leads/lead_scoring"),
    ("crm", "sales/crm/performance/expected_revenue_report"),
    ("crm", "sales/crm/performance/forecast_report"),
    ("crm", "sales/crm/performance/win_loss"),
]

# Directives whose whole block is dropped (layout only, no useful text).
DROP_DIRECTIVES = {
    "image", "figure", "toctree", "meta", "cards", "card", "raw", "include",
    "role", "rst-class", "math", "video", "youtube", "only", "code-block-skip",
}
# Directives turned into a bold label; their body text is kept.
LABELS = {
    "note": "Note", "tip": "Tip", "important": "Important", "warning": "Warning",
    "danger": "Warning", "seealso": "See also", "example": "Example",
    "exercise": "Exercise", "spoiler": "", "highlights": "", "admonition": "",
    "tab": "", "tabs": None, "list-table": None, "group-tab": "",
}

ADORN_RE = re.compile(r"^([=\-~^\"*+#'`:.])\1{2,}\s*$")
DIRECTIVE_RE = re.compile(r"^(\s*)\.\.\s+([\w-]+)::\s*(.*)$")


def _humanize(target: str) -> str:
    name = target.rstrip("/").split("/")[-1]
    return name.replace("_", " ").replace("-", " ").strip().capitalize()


def _convert_roles(text: str) -> str:
    def menu(m: re.Match) -> str:
        inner = re.sub(r"\s+", " ", m.group(1)).replace("-->", ">")
        return f"**{inner.strip()}**"

    def ref(m: re.Match) -> str:
        inner = re.sub(r"\s+", " ", m.group(1)).strip()
        mm = re.match(r"^(.*?)\s*<([^>]+)>$", inner)
        if mm:
            return mm.group(1).strip()
        return _humanize(inner)

    text = re.sub(r":menuselection:`([^`]+)`", menu, text)
    text = re.sub(r":guilabel:`([^`]+)`", lambda m: f"**{re.sub(r'\s+', ' ', m.group(1))}**", text)
    text = re.sub(r":(?:ref|doc):`([^`]+)`", ref, text)
    text = re.sub(r":icon:`[^`]*`\s?", "", text)
    text = re.sub(r":download:`([^`<]+?)\s*<[^>]*>`", r"\1", text)
    text = re.sub(r":[a-z][\w-]*:`([^`]+)`", r"\1", text)  # abbr, dfn, kbd, colour roles...
    # External links: `text <url>`_  /  `text <url>`__
    text = re.sub(r"`([^`<]+?)\s*<(https?://[^>]+)>`__?", r"[\1](\2)", text)
    text = re.sub(r"`([^`]+?)`__?", r"\1", text)
    text = re.sub(r"``([^`]+)``", r"`\1`", text)
    text = re.sub(r":[a-z][\w-]*:`", "", text)  # unbalanced roles (typos in the source)
    return text


def _indent(line: str) -> int:
    return len(line) - len(line.lstrip(" "))


def rst_to_markdown(rst: str) -> tuple[str, str]:
    """Return (title, markdown)."""
    lines = _convert_roles(rst).splitlines()
    out: list[str] = []
    styles: list[tuple[str, bool]] = []  # heading adornment styles in order of appearance
    title = ""
    i = 0
    n = len(lines)
    while i < n:
        line = lines[i]
        stripped = line.strip()

        # Headings with overline: ===\nTitle\n===
        if ADORN_RE.match(line) and i + 2 < n and ADORN_RE.match(lines[i + 2]) and lines[i + 1].strip():
            style = (line.strip()[0], True)
            if style not in styles:
                styles.append(style)
            heading = lines[i + 1].strip()
            out.append("#" * min(styles.index(style) + 1, 6) + " " + heading)
            title = title or heading
            i += 3
            continue
        # Headings with underline only
        if stripped and i + 1 < n and ADORN_RE.match(lines[i + 1]) and not ADORN_RE.match(line) \
                and _indent(line) == 0 and len(lines[i + 1].strip()) >= len(stripped) - 1:
            style = (lines[i + 1].strip()[0], False)
            if style not in styles:
                styles.append(style)
            out.append("#" * min(styles.index(style) + 1, 6) + " " + stripped)
            title = title or stripped
            i += 2
            continue

        m = DIRECTIVE_RE.match(line)
        if m:
            ind, name, arg = len(m.group(1)), m.group(2), m.group(3).strip()
            if name in LABELS:
                label = LABELS[name]
                if label is None:
                    pass
                elif label and arg:
                    out.append(f"**{label}: {arg}**")
                elif label:
                    out.append(f"**{label}:**")
                elif arg:
                    out.append(f"**{arg}**")
                i += 1
                continue
            # Drop the directive and its indented body.
            i += 1
            while i < n and (not lines[i].strip() or _indent(lines[i]) > ind):
                i += 1
            continue

        # Comments and link targets: ".. _label:" or ".. anything"
        if re.match(r"^\s*\.\.(\s|$)", line):
            ind = _indent(line)
            i += 1
            while i < n and lines[i].strip() and _indent(lines[i]) > ind:
                i += 1
            continue
        # Directive options / field lists such as ":show-content:" or ":header-rows: 1"
        if re.match(r"^\s*:[a-z][\w-]*:(\s.*)?$", line):
            i += 1
            continue
        # Substitution-only lines and stray adornments
        if ADORN_RE.match(line):
            i += 1
            continue

        out.append(line.strip() if not re.match(r"^\s*([-*+]|\d+\.|#\.)\s", line) else
                   "  " * min(_indent(line) // 3, 3) + line.strip().replace("#. ", "1. ", 1))
        i += 1

    md = "\n".join(out)
    md = re.sub(r"\n{3,}", "\n\n", md).strip() + "\n"
    return title, md


def main(src: str) -> None:
    root = Path(src) / "content" / "applications"
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for old in OUT_DIR.glob("*.md"):
        old.unlink()
    missing = []
    for module, rel in PAGES:
        path = root / f"{rel}.rst"
        if not path.exists():
            missing.append(rel)
            continue
        title, body = rst_to_markdown(path.read_text(encoding="utf-8"))
        slug = rel.split("/")[-1]
        out = OUT_DIR / f"{module}__{slug}.md"
        header = (
            "---\n"
            f"title: {title}\n"
            f"source_url: {BASE_URL}{rel}.html\n"
            f"module: {module}\n"
            f"license: {LICENSE}\n"
            "---\n\n"
        )
        out.write_text(header + body, encoding="utf-8")
        print(f"{module:10s} {len(body.split()):6d} words  {out.name}")
    if missing:
        print("\nMISSING (not converted):", *missing, sep="\n  ")
        sys.exit(1)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
