"""
Pure-Python fallback implementing the same interface as the compiled sc_parser module.
Used automatically when the C++ extension has not been built yet.
"""
from __future__ import annotations
import re


class Stats:
    def __init__(self, values: list[float]):
        self.count   = len(values)
        self.min_val = min(values) if values else 0.0
        self.max_val = max(values) if values else 0.0
        self.total   = sum(values) if values else 0.0
        self.mean    = self.total / self.count if self.count else 0.0

    def __repr__(self):
        return f"<Stats count={self.count} mean={self.mean:.2f} total={self.total:.2f}>"


class SupplyRecord:
    def __init__(self, key: str = "", value: float = 0.0, label: str = ""):
        self.key   = key
        self.value = value
        self.label = label


def parse_csv_row(row: str, headers: list[str]) -> dict[str, str]:
    fields: list[str] = []
    in_quotes = False
    current = ""
    for ch in row:
        if ch == '"':
            in_quotes = not in_quotes
        elif ch == "," and not in_quotes:
            fields.append(current)
            current = ""
        else:
            current += ch
    fields.append(current)
    return {h: fields[i] if i < len(fields) else "" for i, h in enumerate(headers)}


def compute_stats(values: list[float]) -> Stats:
    return Stats(values)


def is_delayed(expected: str, actual: str) -> bool:
    if not expected or not actual:
        return False
    return actual > expected  # ISO date lexicographic comparison


def aggregate_by_label(records: list[SupplyRecord]) -> list[SupplyRecord]:
    sums: dict[str, float] = {}
    for r in records:
        sums[r.label] = sums.get(r.label, 0.0) + r.value
    return [SupplyRecord("agg", v, k) for k, v in sorted(sums.items())]


def format_currency(amount: float) -> str:
    integer_part = int(amount)
    decimal_part = round((amount - integer_part) * 100)
    formatted = f"{integer_part:,}"
    return f"${formatted}.{decimal_part:02d}"


def tokenize_query(query: str) -> list[str]:
    return [w.lower() for w in re.findall(r"[A-Za-z0-9]+", query)]
