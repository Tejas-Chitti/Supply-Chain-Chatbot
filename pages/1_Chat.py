import streamlit as st
import pandas as pd
from chatbot.query_engine import process_user_query
from utils.formatters import style_dataframe, bar_chart

st.set_page_config(page_title="Supply Chain Chat", page_icon="💬", layout="wide")

# ---------- sidebar ----------
with st.sidebar:
    st.image("https://img.icons8.com/fluency/96/supply-chain.png", width=72)
    st.title("Supply Chain AI")
    st.markdown("Ask anything about inventory, orders, suppliers, or shipments.")
    st.divider()
    if st.button("Clear conversation"):
        st.session_state.messages = []
        st.rerun()
    st.markdown("**Example queries:**")
    examples = [
        "Show all orders currently in transit",
        "Which supplier has the highest reliability score?",
        "What is the total inventory value across all warehouses?",
        "List top 5 products by total order quantity",
        "Show delayed shipments with carrier info",
        "What's the average lead time per supplier country?",
        "Which warehouse is closest to full capacity?",
        "Show monthly order cost trend for 2026",
    ]
    for ex in examples:
        if st.button(ex, use_container_width=True):
            st.session_state.pending_query = ex
            st.rerun()

# ---------- init state ----------
if "messages" not in st.session_state:
    st.session_state.messages = []
if "pending_query" not in st.session_state:
    st.session_state.pending_query = None

# ---------- header ----------
st.title("💬 Supply Chain AI Chatbot")
st.caption("Natural language → SQL → Insights, powered by OpenAI + C++ backend")

# ---------- chat history ----------
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if msg.get("sql"):
            with st.expander("View generated SQL"):
                st.code(msg["sql"], language="sql")
        if msg.get("df") is not None and not msg["df"].empty:
            st.dataframe(style_dataframe(msg["df"]), use_container_width=True)
        if msg.get("stats"):
            _cols = st.columns(min(len(msg["stats"]), 4))
            for i, (col_name, s) in enumerate(msg["stats"].items()):
                with _cols[i % 4]:
                    st.metric(
                        label=f"{col_name} (total)",
                        value=s["formatted_total"],
                        delta=f"avg {s['mean']:.2f}",
                    )

# ---------- handle sidebar button query ----------
if st.session_state.pending_query:
    user_input = st.session_state.pending_query
    st.session_state.pending_query = None
else:
    user_input = st.chat_input("Ask about your supply chain…")

# ---------- process new query ----------
if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):
        with st.spinner("Generating SQL and fetching results…"):
            result = process_user_query(user_input)

        backend_badge = "🟢 C++ backend" if result["backend"] == "cpp" else "🟡 Python backend"
        st.caption(backend_badge)
        st.markdown(result["summary"])

        with st.expander("View generated SQL"):
            st.code(result["sql"], language="sql")

        if not result["df"].empty:
            st.dataframe(style_dataframe(result["df"]), use_container_width=True)

            # Auto-chart: if result has ≤ 2 columns and one is numeric, show bar chart
            df = result["df"]
            num_cols = df.select_dtypes(include="number").columns.tolist()
            cat_cols = df.select_dtypes(exclude="number").columns.tolist()
            if cat_cols and num_cols:
                fig = bar_chart(df, x=cat_cols[0], y=num_cols[0],
                                title=f"{num_cols[0]} by {cat_cols[0]}")
                st.plotly_chart(fig, use_container_width=True)

        if result["stats"]:
            stat_cols = st.columns(min(len(result["stats"]), 4))
            for i, (col_name, s) in enumerate(result["stats"].items()):
                with stat_cols[i % 4]:
                    st.metric(
                        label=f"{col_name} (total)",
                        value=s["formatted_total"],
                        delta=f"avg {s['mean']:.2f}",
                    )

    st.session_state.messages.append({
        "role":    "assistant",
        "content": result["summary"],
        "sql":     result["sql"],
        "df":      result["df"],
        "stats":   result["stats"],
    })
