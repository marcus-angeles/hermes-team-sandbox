"""Tiny module used to exercise the CI pipeline."""


def greet(name: str) -> str:
    """Return a greeting for ``name``; blank names are rejected."""
    cleaned = name.strip()
    if not cleaned:
        raise ValueError("name must not be blank")
    return f"Hello, {cleaned}!"
