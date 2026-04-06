#include <pybind11/pybind11.h>
#include <pybind11/stl.h>
#include "parser.h"

namespace py = pybind11;

PYBIND11_MODULE(sc_parser, m) {
    m.doc() = "Supply Chain C++ parser module — high-performance data utilities";

    // Expose Stats struct
    py::class_<Stats>(m, "Stats")
        .def_readonly("min_val", &Stats::min_val)
        .def_readonly("max_val", &Stats::max_val)
        .def_readonly("mean",    &Stats::mean)
        .def_readonly("total",   &Stats::total)
        .def_readonly("count",   &Stats::count)
        .def("__repr__", [](const Stats& s) {
            return "<Stats count=" + std::to_string(s.count)
                 + " mean="  + std::to_string(s.mean)
                 + " total=" + std::to_string(s.total) + ">";
        });

    // Expose SupplyRecord struct
    py::class_<SupplyRecord>(m, "SupplyRecord")
        .def(py::init<>())
        .def_readwrite("key",   &SupplyRecord::key)
        .def_readwrite("value", &SupplyRecord::value)
        .def_readwrite("label", &SupplyRecord::label);

    // Expose functions
    m.def("parse_csv_row",      &parse_csv_row,
          "Parse a CSV row string into a dict given header names",
          py::arg("row"), py::arg("headers"));

    m.def("compute_stats",      &compute_stats,
          "Compute min/max/mean/total/count for a list of floats",
          py::arg("values"));

    m.def("is_delayed",         &is_delayed,
          "Return True if actual delivery date is after expected (YYYY-MM-DD strings)",
          py::arg("expected"), py::arg("actual"));

    m.def("aggregate_by_label", &aggregate_by_label,
          "Aggregate SupplyRecord list by label, summing values",
          py::arg("records"));

    m.def("format_currency",    &format_currency,
          "Format a float as a USD currency string (e.g. '$1,234.56')",
          py::arg("amount"));

    m.def("tokenize_query",     &tokenize_query,
          "Tokenise a natural-language query into lowercase alphanumeric words",
          py::arg("query"));
}
