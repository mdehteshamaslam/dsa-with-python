# Day 3 · Counters and loops

1 January 2027 · Beginner · [Learning path](../../README.md) · [Python solutions and tests](solutions.py)

A **counter** starts at zero and increases by one whenever something happens. Today we move from counting matches to remembering how many happen in a row. Try the examples before opening each solution.

## 7. Count a target value

Given a list of integers and a target integer, return how many entries equal the target. Use a loop. For `[4, 1, 4, 4]` and target `4`, return `3`.

<details>
<summary>Show the solution and reasoning</summary>

```python
def count_target(values, target):
    """Count every occurrence of target in values."""
    count = 0
    for value in values:
        if value == target:
            count += 1
    return count
```

1. Start at zero because we have looked at no entries yet.
2. Compare each entry with the target. The double equals sign tests whether two values are equal.
3. On a match, add **one** to the count. After the loop, return the count.

| Entry | Equals 4? | Count so far |
| --- | --- | --- |
| 4 | Yes | 1 |
| 1 | No | 1 |
| 4 | Yes | 2 |
| 4 | Yes | 3 |

**Why it works.** Each matching position contributes exactly one. Every other position contributes zero. This counts repeated entries separately.

**Watch out.** Adding the matching value would give 12 here. An empty list or an absent target gives zero. Zero itself is a valid target.

**Cost.** O(n) time because the loop visits all n entries once. O(1) extra space because one counter is enough regardless of list length.

</details>

## 8. Count scores in a range

Given a list of integer scores and two integer limits with `low <= high`, return the number of scores between the limits, including both endpoints. For `[49, 50, 64, 70, 71]` and limits `50` and `70`, return `3`.

<details>
<summary>Show the solution and reasoning</summary>

```python
def count_in_range(scores, low, high):
    """Count scores from low through high, including both limits."""
    count = 0
    for score in scores:
        if low <= score <= high:
            count += 1
    return count
```

1. Set the counter to zero. Visit each score once.
2. Read `low <= score <= high` as two questions. Is the score at least the lower limit? Is it also at most the upper limit?
3. Add one only when both answers are yes. Return the final count after the loop.

| Score | At least 50? | At most 70? | Count so far |
| --- | --- | --- | --- |
| 49 | No | Yes | 0 |
| 50 | Yes | Yes | 1 |
| 64 | Yes | Yes | 2 |
| 70 | Yes | Yes | 3 |
| 71 | Yes | No | 3 |

**Why it works.** A score outside the range fails at least one test. Each score inside passes both, so the counter tracks exactly the qualifying entries.

**Watch out.** Strict comparisons would drop 50 and 70. When the limits are equal, this becomes problem 7. An empty list gives zero.

**Cost.** O(n) time because the loop visits all n entries once. O(1) extra space because one counter is enough regardless of list length.

</details>

## 9. Find the longest passing streak

Given integer scores in chronological order and an integer pass mark, return the longest run of consecutive scores at or above the mark. For `[60, 70, 45, 50, 40]` with pass mark `50`, return `2`.

<details>
<summary>Show the solution and reasoning</summary>

```python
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
```

1. Use two counters. `current` measures the streak ending at the latest score. `best` remembers the longest streak seen anywhere.
2. A passing score extends the current streak by one. If that sets a record, copy the new length into `best`.
3. A failing score breaks the streak. Reset only `current` and keep the record.
4. Return `best` after the last score.

| Score | Action | Current | Best |
| --- | --- | --- | --- |
| 60 | Start a streak | 1 | 1 |
| 70 | Extend it | 2 | 2 |
| 45 | Reset | 0 | 2 |
| 50 | Start again | 1 | 2 |
| 40 | Reset | 0 | 2 |

**Why it works.** Every streak has a last passing score. At that step, `current` equals its full length, and `best` records it if it beats the previous record. Updating immediately also catches a streak that ends at the very last entry.

**Watch out.** The example has three passes overall and a final streak of zero. Neither answers the question. Keep the original order. Empty input or all failures give zero, while all passes give the list length.

**Cost.** O(n) time because the loop visits all n entries once. O(1) extra space because the same two counters handle any number of scores.

</details>

Run `python3 DSA/day-03/solutions.py` from the repository root to check all 16 examples.
