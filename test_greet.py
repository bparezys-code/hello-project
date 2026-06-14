from greet import greet, farewell


def test_greet_with_name():
    assert greet("Alice") == "Hello, Alice!"


def test_greet_without_name():
    assert greet("") == "Hello, World!"


def test_farewell_with_name():
    assert farewell("Bob") == "Goodbye, Bob!"


def test_farewell_without_name():
    assert farewell("") == "Goodbye, World!"
