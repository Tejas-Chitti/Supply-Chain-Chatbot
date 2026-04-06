cmake_minimum_required(VERSION 3.15)
project(sc_parser)

set(CMAKE_CXX_STANDARD 17)

find_package(Python COMPONENTS Interpreter Development REQUIRED)
find_package(pybind11 CONFIG REQUIRED)

pybind11_add_module(sc_parser parser.cpp bindings.cpp)
target_compile_options(sc_parser PRIVATE -O2)
