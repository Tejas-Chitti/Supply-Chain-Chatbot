from __future__ import annotations
import re
import openai
from config import OPENAI_API_KEY, OPENAI_MODEL, DB_SCHEMA_DESCRIPTION

client = openai.OpenAI(api_key=OPENAI_API_KEY)

_SYSTEM_PROMPT = f"""
{DB_SCHEMA_DESCRIPTION}

Your ONLY output must be a single valid MySQL SELECT statement with no markdown fences,
no backticks, no explanation, and no trailing semicolon.
""".strip()


def natural_language_to_sql(user_query: str) -> str:
    """Convert a natural language supply-chain question to a MySQL SELECT query."""
    response = client.chat.completions.create(
        model=OPENAI_MODEL,
        messages=[
            {"role": "system", "content": _SYSTEM_PROMPT},
            {"role": "user",   "content": user_query},
        ],
        temperature=0,
        max_tokens=512,
    )
    raw = response.choices[0].message.content.strip()
    # Strip any accidental markdown fences
    raw = re.sub(r"```(?:sql)?", "", raw, flags=re.IGNORECASE).strip().rstrip(";")
    return raw


def generate_answer_summary(user_query: str, sql: str, rows: list[dict]) -> str:
    """Ask the LLM to produce a concise English summary of the query results."""
    rows_preview = rows[:10]  # Send at most 10 rows to stay within token budget
    content = (
        f"User asked: {user_query}\n\n"
        f"SQL executed:\n{sql}\n\n"
        f"Results (up to 10 rows): {rows_preview}\n\n"
        "Write a concise, business-friendly 1–3 sentence summary of these results "
        "for a supply-chain manager. Do not repeat the SQL."
    )
    response = client.chat.completions.create(
        model=OPENAI_MODEL,
        messages=[
            {"role": "system", "content": "You are a helpful supply chain analyst."},
            {"role": "user",   "content": content},
        ],
        temperature=0.3,
        max_tokens=200,
    )
    return response.choices[0].message.content.strip()
