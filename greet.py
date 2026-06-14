def greet(name):
    """Return a greeting message for the given name."""
    if not name:
        return "Hello, World!"
    return f"Hello, {name}!"


def farewell(name):
    """Return a farewell message for the given name."""
    if not name:
        return "Goodbye, World!"
    return f"Goodbye, {name}!"
