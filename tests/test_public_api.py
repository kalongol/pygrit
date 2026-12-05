"""Public API contract: everything in ``pygrit.__all__`` must be importable."""

import pygrit
from pygrit.all_tests import discover


def test_discover_is_exported_from_package():
    assert pygrit.discover is discover


def test_star_import_exports_every_declared_name():
    namespace = {}
    exec("from pygrit import *", namespace)
    for name in pygrit.__all__:
        assert name in namespace, f"{name} is in __all__ but not exported"
