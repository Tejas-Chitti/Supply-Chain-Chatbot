#include "parser.h"
#include <sstream>
#include <algorithm>
#include <numeric>
#include <iomanip>
#include <cctype>
#include <stdexcept>

// ---------------------------------------------------------------------------
// parse_csv_row
// ---------------------------------------------------------------------------
std::map<std::string, std::string>
parse_csv_row(const std::string& row, const std::vector<std::string>& headers) {
    std::map<std::string, std::string> result;
    std::vector<std::string> fields;
    std::istringstream ss(row);
    std::string field;
    bool in_quotes = false;
    std::string current;

    for (char ch : row) {
        if (ch == '"') {
            in_quotes = !in_quotes;
        } else if (ch == ',' && !in_quotes) {
            fields.push_back(current);
            current.clear();
        } else {
            current += ch;
        }
    }
    fields.push_back(current);

    for (size_t i = 0; i < headers.size() && i < fields.size(); ++i) {
        result[headers[i]] = fields[i];
    }
    return result;
}

// ---------------------------------------------------------------------------
// compute_stats
// ---------------------------------------------------------------------------
Stats compute_stats(const std::vector<double>& values) {
    if (values.empty()) {
        return {0, 0, 0, 0, 0};
    }
    Stats s;
    s.count   = static_cast<int>(values.size());
    s.min_val = *std::min_element(values.begin(), values.end());
    s.max_val = *std::max_element(values.begin(), values.end());
    s.total   = std::accumulate(values.begin(), values.end(), 0.0);
    s.mean    = s.total / s.count;
    return s;
}

// ---------------------------------------------------------------------------
// is_delayed  (date strings: "YYYY-MM-DD")
// ---------------------------------------------------------------------------
bool is_delayed(const std::string& expected, const std::string& actual) {
    if (expected.empty() || actual.empty()) return false;
    // Lexicographic comparison works for ISO date strings
    return actual > expected;
}

// ---------------------------------------------------------------------------
// aggregate_by_label
// ---------------------------------------------------------------------------
std::vector<SupplyRecord>
aggregate_by_label(const std::vector<SupplyRecord>& records) {
    std::map<std::string, double> sums;
    for (const auto& r : records) {
        sums[r.label] += r.value;
    }
    std::vector<SupplyRecord> result;
    result.reserve(sums.size());
    for (const auto& [label, total] : sums) {
        result.push_back({"agg", total, label});
    }
    return result;
}

// ---------------------------------------------------------------------------
// format_currency
// ---------------------------------------------------------------------------
std::string format_currency(double amount) {
    std::ostringstream oss;
    oss << "$" << std::fixed << std::setprecision(2);
    // Insert commas manually
    std::string raw;
    {
        std::ostringstream tmp;
        tmp << std::fixed << std::setprecision(2) << amount;
        raw = tmp.str();
    }
    size_t dot_pos = raw.find('.');
    std::string integer_part = (dot_pos != std::string::npos) ? raw.substr(0, dot_pos) : raw;
    std::string decimal_part = (dot_pos != std::string::npos) ? raw.substr(dot_pos)    : ".00";
    std::string formatted;
    int count = 0;
    for (int i = static_cast<int>(integer_part.size()) - 1; i >= 0; --i) {
        if (count && count % 3 == 0) formatted = "," + formatted;
        formatted = integer_part[i] + formatted;
        ++count;
    }
    return "$" + formatted + decimal_part;
}

// ---------------------------------------------------------------------------
// tokenize_query
// ---------------------------------------------------------------------------
std::vector<std::string> tokenize_query(const std::string& query) {
    std::vector<std::string> tokens;
    std::istringstream ss(query);
    std::string word;
    while (ss >> word) {
        std::string lower;
        lower.reserve(word.size());
        for (char ch : word) {
            if (std::isalnum(static_cast<unsigned char>(ch))) {
                lower += static_cast<char>(std::tolower(static_cast<unsigned char>(ch)));
            }
        }
        if (!lower.empty()) tokens.push_back(lower);
    }
    return tokens;
}
