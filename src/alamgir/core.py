"""Core utilities for the Alamgir project."""

from __future__ import annotations


__all__ = ["greet", "add", "divide"]


def greet(name: str | None = None) -> str:
    """Return a friendly greeting for *name*.

    Args:
        name: The name to greet. Leading/trailing whitespace is trimmed.
            When ``None`` or empty, a default greeting is returned.

    Returns:
        A greeting string.
    """
    clean = (name or "").strip()
    if not clean:
        clean = "stranger"
    return f"Hello, {clean}!"


def add(a: float, b: float) -> float:
    """Add two numbers and return the result."""
    return a + b


def divide(a: float, b: float) -> float:
    """Divide *a* by *b*.

    Raises:
        ZeroDivisionError: If *b* is zero.
    """
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero")
    return a / b
