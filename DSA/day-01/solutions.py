def add(a, b):
    """Return the sum of two integers."""
    return a + b


def sum_to(n):
    """Add every integer from 1 through n, where n is nonnegative."""
    total = 0
    for number in range(1, n + 1):
        total += number
    return total


def sum_even(numbers):
    """Return the sum of all even entries, including repeats."""
    total = 0
    for number in numbers:
        if number % 2 == 0:
            total += number
    return total


if __name__ == "__main__":
    assert add(7, -3) == 4
    assert add(0, 5) == 5
    assert add(-4, 4) == 0
    assert add(-3, -2) == -5

    assert sum_to(0) == 0
    assert sum_to(1) == 1
    assert sum_to(4) == 10
    assert sum_to(100) == 5050

    assert sum_even([3, 4, -2, 4, 5]) == 6
    assert sum_even([]) == 0
    assert sum_even([1, 3, 5]) == 0
    assert sum_even([0, -6]) == -6
    print("Day 1 passed all 12 checks.")
