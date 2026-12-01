"""Tests for the Alamgir core module."""

from __future__ import annotations

import pytest

from alamgir import add, divide, greet


def test_greet_default():
    assert greet() == "Hello, stranger!"
    assert greet("") == "Hello, stranger!"


def test_greet_strips_whitespace():
    assert greet("  Alamgir  ") == "Hello, Alamgir!"


def test_add():
    assert add(2, 3) == 5
    assert add(1.5, 2.5) == 4.0


def test_divide():
    assert divide(10, 2) == 5.0


def test_divide_by_zero_raises():
    with pytest.raises(ZeroDivisionError):
        divide(1, 0)
