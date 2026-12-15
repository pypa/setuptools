from .. import base, cygwin, msvc, unix, zos
from .. import Compiler
from .. import (
    CygwinCCompiler,
    MSVCCompiler,
    UnixCCompiler,
    ZosCCompiler,
    get_compilers,
    get_default_compiler,
    new_compiler,
)


def test_public_api_exports_compiler_classes():
    assert Compiler is base.Compiler
    assert UnixCCompiler is unix.Compiler
    assert MSVCCompiler is msvc.Compiler
    assert CygwinCCompiler is cygwin.Compiler
    assert ZosCCompiler is zos.Compiler
    assert all(
        issubclass(cls, Compiler)
        for cls in (UnixCCompiler, MSVCCompiler, CygwinCCompiler, ZosCCompiler)
    )


def test_public_factories_match_registry():
    assert set(get_compilers()) >= {'unix', 'msvc', 'cygwin', 'zos'}
    assert get_default_compiler() in get_compilers()
    assert isinstance(new_compiler(), Compiler)