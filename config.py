import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o")

DB_CONFIG = {
    "host": os.getenv("DB_HOST", "localhost"),
    "port": int(os.getenv("DB_PORT", 3306)),
    "database": os.getenv("DB_NAME", "supply_chain_db"),
    "user": os.getenv("DB_USER", "root"),
    "password": os.getenv("DB_PASSWORD", ""),
}

DB_SCHEMA_DESCRIPTION = """
You are a supply chain database expert. The MySQL database has the following tables:

1. suppliers (supplier_id, name, country, contact_email, lead_time_days, reliability_score)
   - Vendors/suppliers providing goods; reliability_score is 0–100

2. products (product_id, name, sku, category, unit_price, unit_of_measure)
   - Items in the supply chain catalog

3. warehouses (warehouse_id, name, location, capacity_units, current_stock_units)
   - Storage facilities with capacity tracking

4. inventory (inventory_id, product_id, warehouse_id, quantity, last_updated)
   - Current stock levels per product per warehouse

5. orders (order_id, product_id, supplier_id, quantity, order_date, expected_delivery,
           actual_delivery, status, total_cost)
   - Purchase orders; status: 'pending', 'in_transit', 'delivered', 'cancelled'

6. shipments (shipment_id, order_id, warehouse_id, shipped_date, arrival_date,
              carrier, tracking_number, status)
   - Logistics tracking for each order

Rules:
- Always use proper JOINs when data spans multiple tables.
- Use aliases for readability.
- Return only the SQL query, no explanation.
- Use DATE_FORMAT, DATEDIFF, or aggregation functions where needed.
- Never use DROP, DELETE, UPDATE, INSERT, or any DDL/DML other than SELECT.
"""
