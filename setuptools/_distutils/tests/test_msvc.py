from distutils.command.build_ext import build_ext
from distutils.compilers.C.msvc import Compiler
from distutils.core import Distribution
from distutils.extension import Extension

import pytest


class DummyMSVCCompiler(Compiler):
    def __init__(self):
        super().__init__()
        self.initialized = True
        self.cc = 'cl.exe'
        self.compile_options = ['/nologo']
        self.compile_options_debug = ['/nologo']
        self.calls = []

    def initialize(self, plat_name=None):
        pass

    def call(self, cmd, **kwargs):
        self.calls.append(list(cmd))


class RecordingCompiler(Compiler):
    def __init__(self):
        super().__init__()
        self.initialized = True
        self.target_langs = []

    def initialize(self, plat_name=None):
        pass

    def compile(self, sources, *args, target_lang=None, **kwargs):
        self.target_langs.append(target_lang)
        return []

    def link_shared_object(self, *args, **kwargs):
        pass


@pytest.mark.parametrize(
    ('target_lang', 'extra_postargs', 'expected_flag', 'expects_cpp_opts'),
    [
        (None, None, '/Tc', False),
        ('c++', None, '/Tp', True),
        (None, ['/TP'], '/Tp', True),
        (None, ['/TP', '/std:c++20'], '/Tp', True),
    ],
)
def test_compile_c_source_language(
    tmp_path, target_lang, extra_postargs, expected_flag, expects_cpp_opts
):
    src = tmp_path / 'myext.c'
    src.write_text('int answer(void) { return 42; }\n')
    compiler = DummyMSVCCompiler()

    compiler.compile(
        [str(src)],
        output_dir=str(tmp_path / 'build'),
        extra_postargs=extra_postargs,
        target_lang=target_lang,
    )

    (cmd,) = compiler.calls
    assert any(arg.startswith(expected_flag) and arg.endswith('myext.c') for arg in cmd)
    assert ('/EHsc' in cmd) is expects_cpp_opts


def test_build_ext_passes_extension_language_to_compile(tmp_path):
    src = tmp_path / 'myext.c'
    src.write_text('int answer(void) { return 42; }\n')
    ext = Extension('myext', [str(src)], language='c++')
    dist = Distribution({'name': 'xx', 'ext_modules': [ext]})
    cmd = build_ext(dist)
    cmd.finalize_options()
    cmd.build_lib = str(tmp_path / 'lib')
    cmd.build_temp = str(tmp_path / 'temp')
    cmd.compiler = RecordingCompiler()

    cmd.build_extension(ext)

    assert cmd.compiler.target_langs == ['c++']
