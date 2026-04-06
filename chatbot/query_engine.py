from __future__ import annotations
import pandas as pd
from database.connection import execute_query
from chatbot.nl_to_sql import natural_language_to_sql, generate_answer_summary
from cpp_modules import compute_stats, tokenize_query, format_currency, CPP_BACKEND


def _is_safe_select(sql: str) -> bool:
    """Reject any non-SELECT statement (safety guard)."""
    clean = sql.strip().upper()
    forbidden = ("INSERT", "UPDATE", "DELETE", "DROP", "ALTER", "CREATE",
                 "TRUNCATE", "REPLACE", "GRANT", "REVOKE")
    if not clean.startswith("SELECT"):
        return False
    for kw in forbidden:
        if kw in clean:
            return False
    return True


def process_user_query(user_query: str) -> dict:
    """
    Full pipeline:
      1. NL → SQL  (OpenAI)
      2. Safety check
      3. Execute on MySQL
      4. C++ stats on numeric columns
      5. Generate English summary  (OpenAI)

    Returns a dict with keys: sql, df, summary, stats, backend
    """
    # Step 1 – translate
    sql = natural_language_to_sql(user_query)

    # Step 2 – safety guard
    if not _is_safe_select(sql):
        return {
            "sql":     sql,
            "df":      pd.DataFrame(),
            "summary": "Blocked: only SELECT queries are permitted.",
            "stats":   {},
            "backend": "cpp" if CPP_BACKEND else "python",
        }

    # Step 3 – execute
    rows, columns = execute_query(sql)
    if rows is None:
        return {
            "sql":     sql,
            "df":      pd.DataFrame(),
            "summary": "Query failed. Check the database connection.",
            "stats":   {},
            "backend": "cpp" if CPP_BACKEND else "python",
        }

    df = pd.DataFrame(rows, columns=columns)

    # Step 4 – C++ numeric stats
    numeric_stats: dict[str, dict] = {}
    for col in df.select_dtypes(include="number").columns:
        values = df[col].dropna().tolist()
        if values:
            s = compute_stats([float(v) for v in values])
            numeric_stats[col] = {
                "min":   s.min_val,
                "max":   s.max_val,
                "mean":  s.mean,
                "total": s.total,
                "count": s.count,
                "formatted_total": format_currency(s.total),
            }

    # Pre-process query tokens via C++ (query understanding / logging)
    _ = tokenize_query(user_query)

    # Step 5 – summary
    summary = generate_answer_summary(user_query, sql, rows)

    return {
        "sql":     sql,
        "df":      df,
        "summary": summary,
        "stats":   numeric_stats,
        "backend": "cpp" if CPP_BACKEND else "python",
    }
