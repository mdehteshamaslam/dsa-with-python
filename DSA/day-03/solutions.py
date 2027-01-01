def count_target(values, target):
    """Count every occurrence of target in values."""
    count = 0
    for value in values:
        if value == target:
            count += 1
    return count


def count_in_range(scores, low, high):
    """Count scores from low through high, including both limits."""
    count = 0
    for score in scores:
        if low <= score <= high:
            count += 1
    return count


def longest_passing_streak(scores, pass_mark):
    """Return the greatest number of consecutive passing scores."""
    current = 0
    best = 0
    for score in scores:
        if score >= pass_mark:
            current += 1
            if current > best:
                best = current
        else:
            current = 0
    return best


if __name__ == "__main__":
    assert count_target([4, 1, 4, 4], 4) == 3
    assert count_target([], 0) == 0
    assert count_target([1, 2], 3) == 0
    assert count_target([0, -1, 0], 0) == 2
    assert count_target([-2, -2], -2) == 2

    assert count_in_range([49, 50, 64, 70, 71], 50, 70) == 3
    assert count_in_range([], 0, 1) == 0
    assert count_in_range([4, 1, 4, 4], 4, 4) == 3
    assert count_in_range([-5, -2, 0], -5, -2) == 2
    assert count_in_range([1, 9], 2, 8) == 0

    assert longest_passing_streak([60, 70, 45, 50, 40], 50) == 2
    assert longest_passing_streak([], 50) == 0
    assert longest_passing_streak([20, 30], 50) == 0
    assert longest_passing_streak([50, 51, 52], 50) == 3
    assert longest_passing_streak([55, 30, 70, 80, 90], 50) == 3
    assert longest_passing_streak([50, 49, 50], 50) == 1
    print("Day 3 passed all 16 checks.")
