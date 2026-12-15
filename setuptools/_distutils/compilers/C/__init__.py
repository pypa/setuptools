"""Public API for the C compiler implementations.

This module is the supported import surface for consumers that need the
compiler abstraction without reaching into implementation modules.
"""

from __future__ import annotations

from .base import (
    Compiler,
    gen_lib_options,
    gen_preprocess_options,
    get_compilers,
    get_default_compiler,
    new_compiler,
)
from . import cygwin, msvc, unix, zos
from ..errors import Error, PlatformError, UnknownFileType
from .errors import CompileError, LibError, LinkError, PreprocessError

CygwinCCompiler = cygwin.Compiler
MSVCCompiler = msvc.Compiler
UnixCCompiler = unix.Compiler
ZosCCompiler = zos.Compiler

__all__ = [
    "Compiler",
    "CompileError",
    "CygwinCCompiler",
    "Error",
    "LibError",
    "LinkError",
    "MSVCCompiler",
    "PlatformError",
    "PreprocessError",
    "UnixCCompiler",
    "UnknownFileType",
    "ZosCCompiler",
    "gen_lib_options",
    "gen_preprocess_options",
    "get_compilers",
    "get_default_compiler",
    "new_compiler",
    "show_compilers",
]


def show_compilers() -> None:
    """Print the available compilers and their descriptions."""
    from ...fancy_getopt import FancyGetopt

    compilers = sorted(
        ("compiler=" + name, None, cls.description)
        for name, cls in get_compilers().items()
    )
    FancyGetopt(compilers).print_help("List of available compilers:")