import streamlit as st
import pandas as pd
from database.connection import execute_query
from utils.formatters import bar_chart, pie_chart, line_chart, style_dataframe
from cpp_modules import compute_stats, format_currency

st.set_page_config(page_title="Supply Chain Dashboard", page_icon="📊", layout="wide")

with st.sidebar:
    st.image("https://img.icons8.com/fluency/96/supply-chain.png", width=72)
    st.title("Dashboard")
    st.markdown("Real-time supply chain analytics.")

st.title("📊 Supply Chain Analytics Dashboard")
st.caption("Live data from MySQL · Analytics accelerated by C++ backend")

# ── helper ────────────────────────────────────────────────────────────────
def fetch(sql: str) -> pd.DataFrame:
    rows, cols = execute_query(sql)
    if rows is None:
        return pd.DataFrame()
    return pd.DataFrame(rows, columns=cols)

# ══════════════════════════════════════════════════════════════════════════
# ROW 1 – KPI cards
# ══════════════════════════════════════════════════════════════════════════
kpi_sql = {
    "total_orders":      "SELECT COUNT(*) AS v FROM orders",
    "total_cost":        "SELECT SUM(total_cost) AS v FROM orders WHERE status='delivered'",
    "in_transit":        "SELECT COUNT(*) AS v FROM orders WHERE status='in_transit'",
    "pending":           "SELECT COUNT(*) AS v FROM orders WHERE status='pending'",
    "low_stock_items":   "SELECT COUNT(*) AS v FROM inventory WHERE quantity < 200",
    "delayed_shipments": "SELECT COUNT(*) AS v FROM shipments WHERE status='delayed'",
}

kpi_vals: dict[str, float] = {}
for key, sql in kpi_sql.items():
    df = fetch(sql)
    kpi_vals[key] = float(df.iloc[0, 0]) if not df.empty and df.iloc[0, 0] is not None else 0.0

c1, c2, c3, c4, c5, c6 = st.columns(6)
c1.metric("Total Orders",        int(kpi_vals["total_orders"]))
c2.metric("Revenue (Delivered)", format_currency(kpi_vals["total_cost"]))
c3.metric("In Transit",          int(kpi_vals["in_transit"]))
c4.metric("Pending",             int(kpi_vals["pending"]))
c5.metric("Low-Stock Items",     int(kpi_vals["low_stock_items"]), delta_color="inverse")
c6.metric("Delayed Shipments",   int(kpi_vals["delayed_shipments"]), delta_color="inverse")

st.divider()

# ══════════════════════════════════════════════════════════════════════════
# ROW 2 – Order status breakdown + Cost by supplier
# ══════════════════════════════════════════════════════════════════════════
col1, col2 = st.columns(2)

with col1:
    st.subheader("Order Status Breakdown")
    df_status = fetch("""
        SELECT status, COUNT(*) AS order_count
        FROM orders GROUP BY status ORDER BY order_count DESC
    """)
    if not df_status.empty:
        st.plotly_chart(pie_chart(df_status, "status", "order_count",
                                  "Orders by Status"), use_container_width=True)

with col2:
    st.subheader("Total Cost by Supplier")
    df_supplier_cost = fetch("""
        SELECT s.name AS supplier, SUM(o.total_cost) AS total_cost
        FROM orders o JOIN suppliers s ON o.supplier_id = s.supplier_id
        WHERE o.status = 'delivered'
        GROUP BY s.name ORDER BY total_cost DESC LIMIT 8
    """)
    if not df_supplier_cost.empty:
        st.plotly_chart(bar_chart(df_supplier_cost, "supplier", "total_cost",
                                  "Delivered Order Cost per Supplier"), use_container_width=True)

# ══════════════════════════════════════════════════════════════════════════
# ROW 3 – Monthly order trend + Warehouse utilisation
# ══════════════════════════════════════════════════════════════════════════
col3, col4 = st.columns(2)

with col3:
    st.subheader("Monthly Order Cost Trend")
    df_trend = fetch("""
        SELECT DATE_FORMAT(order_date, '%Y-%m') AS month,
               SUM(total_cost)                  AS total_cost,
               COUNT(*)                          AS order_count
        FROM orders
        GROUP BY month ORDER BY month
    """)
    if not df_trend.empty:
        st.plotly_chart(line_chart(df_trend, "month", "total_cost",
                                   "Monthly Order Cost"), use_container_width=True)

with col4:
    st.subheader("Warehouse Utilisation (%)")
    df_wh = fetch("""
        SELECT name,
               ROUND(current_stock_units / capacity_units * 100, 1) AS utilisation_pct
        FROM warehouses
        ORDER BY utilisation_pct DESC
    """)
    if not df_wh.empty:
        st.plotly_chart(bar_chart(df_wh, "name", "utilisation_pct",
                                  "Warehouse Utilisation"), use_container_width=True)

# ══════════════════════════════════════════════════════════════════════════
# ROW 4 – Top products by quantity + Supplier reliability
# ══════════════════════════════════════════════════════════════════════════
col5, col6 = st.columns(2)

with col5:
    st.subheader("Top Products by Order Quantity")
    df_prod = fetch("""
        SELECT p.name AS product, SUM(o.quantity) AS total_qty
        FROM orders o JOIN products p ON o.product_id = p.product_id
        GROUP BY p.name ORDER BY total_qty DESC LIMIT 8
    """)
    if not df_prod.empty:
        # C++ stats on total_qty
        vals = df_prod["total_qty"].astype(float).tolist()
        s = compute_stats(vals)
        st.caption(f"Max: {int(s.max_val)} units · Avg: {s.mean:.0f} units")
        st.plotly_chart(bar_chart(df_prod, "product", "total_qty",
                                  "Top Products"), use_container_width=True)

with col6:
    st.subheader("Supplier Reliability Scores")
    df_rel = fetch("""
        SELECT name, country, reliability_score, lead_time_days
        FROM suppliers ORDER BY reliability_score DESC
    """)
    if not df_rel.empty:
        st.plotly_chart(bar_chart(df_rel, "name", "reliability_score",
                                  "Reliability Score (0–100)", color="country"),
                        use_container_width=True)

# ══════════════════════════════════════════════════════════════════════════
# ROW 5 – Inventory table + Shipment status
# ══════════════════════════════════════════════════════════════════════════
st.divider()
col7, col8 = st.columns([3, 2])

with col7:
    st.subheader("Current Inventory Levels")
    df_inv = fetch("""
        SELECT p.name AS product, p.category, w.name AS warehouse,
               i.quantity, p.unit_price,
               ROUND(i.quantity * p.unit_price, 2) AS stock_value
        FROM inventory i
        JOIN products p  ON i.product_id  = p.product_id
        JOIN warehouses w ON i.warehouse_id = w.warehouse_id
        ORDER BY stock_value DESC
    """)
    if not df_inv.empty:
        st.dataframe(style_dataframe(df_inv), use_container_width=True, height=320)

with col8:
    st.subheader("Active Shipments")
    df_ship = fetch("""
        SELECT s.tracking_number, s.carrier, s.status,
               s.shipped_date, s.arrival_date,
               w.name AS destination
        FROM shipments s
        JOIN warehouses w ON s.warehouse_id = w.warehouse_id
        WHERE s.status IN ('in_transit','delayed','preparing')
        ORDER BY s.shipped_date DESC
    """)
    if not df_ship.empty:
        st.dataframe(style_dataframe(df_ship), use_container_width=True, height=320)
