def last_digit(number):
    """Return the ones digit, ignoring the sign."""
    return abs(number) % 10


def digit_sum(number):
    """Add the decimal digits of the magnitude."""
    remaining = abs(number)
    total = 0
    while remaining > 0:
        digit = remaining % 10
        total += digit
        remaining //= 10
    return total


def reverse_integer(number):
    """Reverse the digits and restore the original sign."""
    remaining = abs(number)
    result = 0
    while remaining > 0:
        digit = remaining % 10
        result = result * 10 + digit
        remaining //= 10
    if number < 0:
        return -result
    return result


if __name__ == "__main__":
    assert last_digit(-507) == 7
    assert last_digit(0) == 0
    assert last_digit(130) == 0
    assert last_digit(9) == 9
    assert last_digit(-1) == 1

    assert digit_sum(-507) == 12
    assert digit_sum(0) == 0
    assert digit_sum(1000) == 1
    assert digit_sum(999) == 27
    assert digit_sum(-6) == 6

    assert reverse_integer(-5070) == -705
    assert reverse_integer(0) == 0
    assert reverse_integer(1200) == 21
    assert reverse_integer(-8) == -8
    assert reverse_integer(1001) == 1001
    assert reverse_integer(123) == 321
    print("Day 4 passed all 16 checks.")
