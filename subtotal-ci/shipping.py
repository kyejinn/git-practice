def calculate_shipping(amount):
    if amount >= 50000:
        return 0
    return 3000


def apply_discount(amount, discount_rate):
    if not 0 <= discount_rate <= 100:
        raise ValueError("할인율은 0~100 사이여야 합니다.")

    return amount * (1 - discount_rate / 100)
