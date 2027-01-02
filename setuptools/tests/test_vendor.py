from importlib import reload
import sys

import setuptools._vendor.jaraco.context as jaraco_context


def test_jaraco_context_uses_vendored_tarfile_on_python_311(monkeypatch):
    monkeypatch.setattr(sys, "version_info", (3, 11, 0))
    monkeypatch.setitem(sys.modules, "backports", None)

    try:
        reload(jaraco_context)
        tarfile_module = jaraco_context.tarfile
    finally:
        monkeypatch.undo()
        reload(jaraco_context)

    assert tarfile_module.__name__ == "setuptools._vendor.backports.tarfile"
