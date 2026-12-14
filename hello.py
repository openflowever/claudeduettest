"""A tiny test print script for the claude-duet-test repo."""


def greet(name: str = "world") -> str:
    """Return a friendly greeting for the given name."""
    name = name.strip() or "world"
    return f"Hello, {name}!"


if __name__ == "__main__":
    print(greet())
