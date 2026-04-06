"""
Supply Chain AI Chatbot — main entry point.
Run with:  streamlit run app.py
"""
import streamlit as st
from database.connection import get_connection, run_schema_setup
from cpp_modules import CPP_BACKEND

st.set_page_config(
    page_title="Supply Chain AI",
    page_icon="🏭",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── sidebar ────────────────────────────────────────────────────────────────
with st.sidebar:
    st.image("https://img.icons8.com/fluency/96/supply-chain.png", width=72)
    st.title("Supply Chain AI")
    st.markdown("---")
    st.markdown("**Navigation**")
    st.page_link("app.py",              label="Home",              icon="🏠")
    st.page_link("pages/1_Chat.py",     label="AI Chatbot",        icon="💬")
    st.page_link("pages/2_Dashboard.py",label="Analytics Dashboard",icon="📊")
    st.markdown("---")

    # Database connection status
    conn = get_connection()
    if conn:
        conn.close()
        st.success("MySQL connected")
    else:
        st.error("MySQL not connected")

    # C++ backend status
    if CPP_BACKEND:
        st.success("C++ backend active")
    else:
        st.warning("Python fallback (C++ not compiled)")

    # DB setup button
    st.markdown("---")
    if st.button("Initialize / Reset Database", use_container_width=True):
        with st.spinner("Setting up database…"):
            ok = run_schema_setup()
        if ok:
            st.success("Database initialized with sample data!")
        else:
            st.error("Setup failed — check DB credentials in .env")

# ── main page ──────────────────────────────────────────────────────────────
st.title("🏭 Supply Chain AI Chatbot")
st.markdown(
    """
    Welcome to the **Supply Chain AI Chatbot** — your single-query interface to
    the entire supply chain database.

    ### What can you do here?
    | Page | Description |
    |------|-------------|
    | 💬 **AI Chatbot** | Ask questions in plain English — the AI converts them to SQL and returns results + insights |
    | 📊 **Analytics Dashboard** | Live charts for orders, inventory, shipments, and supplier performance |

    ### How it works
    ```
    Your question  →  OpenAI GPT-4o  →  MySQL query  →  C++ stats engine  →  Answer + chart
    ```

    ### Tech stack
    - **Streamlit** — interactive web interface
    - **OpenAI API (GPT-4o)** — natural language to SQL conversion
    - **MySQL** — supply chain relational database
    - **C++ (pybind11)** — high-performance stats and parsing module

    ---
    👈 Use the **sidebar** to navigate, or click below.
    """
)

c1, c2 = st.columns(2)
with c1:
    st.page_link("pages/1_Chat.py", label="Open AI Chatbot", icon="💬",
                 use_container_width=True)
with c2:
    st.page_link("pages/2_Dashboard.py", label="Open Dashboard", icon="📊",
                 use_container_width=True)

# ── quick DB status table ──────────────────────────────────────────────────
st.divider()
st.subheader("Database Status")

from database.connection import execute_query

table_counts = {}
for tbl in ("suppliers", "products", "warehouses", "inventory", "orders", "shipments"):
    rows, _ = execute_query(f"SELECT COUNT(*) AS n FROM {tbl}")
    table_counts[tbl] = rows[0]["n"] if rows else "—"

import pandas as pd
df_status = pd.DataFrame(
    [{"Table": k, "Row count": v} for k, v in table_counts.items()]
)
st.dataframe(df_status, use_container_width=False, hide_index=True)
