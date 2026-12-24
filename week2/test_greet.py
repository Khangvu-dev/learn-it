from greet import greet


def test_greet():
    assert greet("Khang") == "Hi Khang!"
    assert greet("Minh") == "Hi Minh!"