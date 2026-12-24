from area import rectangle_area


def test_rectangle_area():
    assert rectangle_area(4, 5) == 20
    assert rectangle_area(10, 2) == 20