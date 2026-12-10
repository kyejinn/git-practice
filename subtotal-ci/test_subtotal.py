from subtotal import subtotal


def test_normal():
    assert subtotal([100, 200, 300]) == 600


def test_zero():
    assert subtotal([0, 0, 0]) == 0


def test_negative():
    assert subtotal([-100, 200, 300]) == 400
