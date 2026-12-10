import pytest

from shipping import apply_discount, calculate_shipping


@pytest.mark.parametrize(
    "amount, expected",
    [
        (49999, 3000),
        (50000, 0),
        (50001, 0),
    ],
)
def test_shipping(amount, expected):
    assert calculate_shipping(amount) == expected


@pytest.mark.parametrize("discount_rate", [-1, 101])
def test_invalid_discount(discount_rate):
    with pytest.raises(ValueError):
        apply_discount(10000, discount_rate)


def test_normal_discount():
    assert apply_discount(10000, 10) == 9000
