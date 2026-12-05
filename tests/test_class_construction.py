"""Classe de teste que exige argumentos de construtor (issue #14)."""

from __future__ import annotations

import pytest

from pygrit.all_tests import TestConstructionError, discover
from pygrit.test_lab.lab import TestLab


def _write(tmp_path, source: str):
    module = tmp_path / "test_case.py"
    module.write_text(source, encoding="utf-8")
    return module


def test_missing_constructor_args_raise_a_clear_error(tmp_path):
    _write(
        tmp_path,
        "class NeedsArgs:\n"
        "    def __init__(self, value):\n"
        "        self.value = value\n"
        "    def test_ok(self):\n"
        "        assert True\n",
    )
    lab = TestLab(discover(tmp_path))
    summary = lab.run()

    assert summary.failed == 1
    error = summary.failures[0].error
    assert isinstance(error, TestConstructionError)
    assert error.cls.__name__ == "NeedsArgs"
    message = str(error)
    # A mensagem precisa dizer o que fazer, não só repetir o TypeError.
    assert "NeedsArgs" in message
    assert "sem argumentos" in message
    assert "TestLab" in message


def test_async_class_with_missing_args_raises_the_same_error(tmp_path):
    _write(
        tmp_path,
        "class NeedsArgsAsync:\n"
        "    def __init__(self, value):\n"
        "        self.value = value\n"
        "    async def test_async(self):\n"
        "        assert True\n",
    )
    summary = TestLab(discover(tmp_path)).run()
    assert isinstance(summary.failures[0].error, TestConstructionError)


def test_zero_arg_class_still_runs_its_tests(tmp_path):
    _write(
        tmp_path,
        "class Fine:\n"
        "    def test_ok(self):\n"
        "        assert True\n",
    )
    summary = TestLab(discover(tmp_path)).run()
    assert (summary.passed, summary.failed) == (1, 0)


def test_type_error_raised_inside_tests_stays_a_normal_failure(tmp_path):
    """Um TypeError vindo do corpo do teste não é erro de construção."""
    _write(
        tmp_path,
        "class BodyRaises:\n"
        "    def test_boom(self):\n"
        "        raise TypeError('boom from the test body')\n",
    )
    summary = TestLab(discover(tmp_path)).run()
    error = summary.failures[0].error
    assert isinstance(error, TypeError)
    assert not isinstance(error, TestConstructionError)


def test_construction_error_is_a_type_error_for_backwards_compat():
    assert issubclass(TestConstructionError, TypeError)
    with pytest.raises(TypeError):
        raise TestConstructionError(int, TypeError("x"))
