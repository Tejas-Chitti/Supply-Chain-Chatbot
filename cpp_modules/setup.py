"""
Build the sc_parser C++ extension.

Usage:
    pip install pybind11
    python setup.py build_ext --inplace
"""
from setuptools import setup, Extension
import pybind11

ext = Extension(
    name="sc_parser",
    sources=["parser.cpp", "bindings.cpp"],
    include_dirs=[pybind11.get_include()],
    language="c++",
    extra_compile_args=["-std=c++17", "-O2"],   # Linux/Mac
    # For Windows (MSVC) swap the above for:
    # extra_compile_args=["/std:c++17", "/O2"],
)

setup(
    name="sc_parser",
    version="1.0",
    ext_modules=[ext],
)
