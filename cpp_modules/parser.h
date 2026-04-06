#pragma once
#include <string>
#include <vector>
#include <map>

// Supply chain data parsing and analytics utilities implemented in C++
// for high-performance backend processing.

struct SupplyRecord {
    std::string key;
    double      value;
    std::string label;
};

// Parse a raw CSV row into key=value pairs
std::map<std::string, std::string> parse_csv_row(const std::string& row,
                                                   const std::vector<std::string>& headers);

// Compute summary statistics over a column of numeric values
struct Stats {
    double min_val;
    double max_val;
    double mean;
    double total;
    int    count;
};
Stats compute_stats(const std::vector<double>& values);

// Detect delayed orders: expected < actual delivery (both as "YYYY-MM-DD")
bool is_delayed(const std::string& expected, const std::string& actual);

// Aggregate records by label, summing values
std::vector<SupplyRecord> aggregate_by_label(const std::vector<SupplyRecord>& records);

// Format a cost value into a human-readable string (e.g. "$1,234.56")
std::string format_currency(double amount);

// Tokenise a natural-language query into lowercase words (pre-processing helper)
std::vector<std::string> tokenize_query(const std::string& query);
