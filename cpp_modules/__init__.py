"""
Attempt to import the compiled C++ sc_parser extension.
Fall back to the pure-Python implementation if the extension is unavailable.
"""
try:
    from sc_parser import (          # compiled pybind11 module
        Stats,
        SupplyRecord,
        parse_csv_row,
        compute_stats,
        is_delayed,
        aggregate_by_label,
        format_currency,
        tokenize_query,
    )
    CPP_BACKEND = True
except ImportError:
    from cpp_modules.sc_parser_fallback import (  # pure-Python fallback
        Stats,
        SupplyRecord,
        parse_csv_row,
        compute_stats,
        is_delayed,
        aggregate_by_label,
        format_currency,
        tokenize_query,
    )
    CPP_BACKEND = False
