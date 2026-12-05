"""Contratos da API pública exposta em ``pygrit/__init__.py``.

Cobre o bug em que ``__all__`` anunciava ``discover`` sem o nome estar
importado no módulo, quebrando ``from pygrit import *``.
"""

from __future__ import annotations

import pygrit


def test_every_name_in_all_is_importable() -> None:
    missing = [name for name in pygrit.__all__ if not hasattr(pygrit, name)]
    assert missing == [], f"__all__ names not present on module: {missing}"


def test_star_import_exposes_discover() -> None:
    namespace: dict[str, object] = {}
    exec("from pygrit import *", namespace)  # noqa: S102

    assert namespace["discover"] is pygrit.all_tests.discover


def test_discover_is_reachable_as_attribute() -> None:
    assert callable(pygrit.discover)
