# Day 1 · Addition and running totals

30 December 2026 · Beginner · [Learning path](../../README.md) · [Python solutions and tests](solutions.py)

A **running total** stores the sum so far. Today you will build one, then decide which numbers belong in it.

## 1. Add two integers

Given two whole numbers, which may be negative, return their sum. For example, `add(7, -3)` should return `4`.

<details>
<summary>Show the solution and reasoning</summary>

```python
def add(a, b):
    """Return the sum of two integers."""
    return a + b
```

A function is a named set of instructions. Here `a` and `b` name the two inputs. Python evaluates `a + b`, then `return` sends the result back to the caller.

For `add(7, -3)`, start at 7 on a number line. Adding −3 moves three places left, landing on 4. Adding zero leaves the input unchanged. Opposite numbers cancel out.

**Common mistake** — Text behaves differently. `"7" + "3"` joins two strings into `"73"`. Use integers for arithmetic.

**Cost** — One addition and no loop take O(1) time and O(1) extra space for fixed-size numbers.

</details>

## 2. Sum the integers from 1 through n

Given a nonnegative integer `n`, return `1 + 2 + … + n` using a loop. For `n = 4`, return `10`. For `n = 0`, return `0`.

<details>
<summary>Show the solution and reasoning</summary>

```python
def sum_to(n):
    """Add every integer from 1 through n, where n is nonnegative."""
    total = 0
    for number in range(1, n + 1):
        total += number
    return total
```

We can reuse the first problem's addition. Keep the sum so far in a variable called `total`. Start at zero because we have seen no numbers yet. The loop visits each number in order. Python stops **before** the second argument of `range`, so we use `n + 1` to include `n`.

| Number | Old total | New total |
| --- | --- | --- |
| 1 | 0 | 0 + 1 = 1 |
| 2 | 1 | 1 + 2 = 3 |
| 3 | 3 | 3 + 3 = 6 |
| 4 | 6 | 6 + 4 = 10 |

`total += number` means `total = total + number`. After each step, the total contains every number through the current one exactly once. When the loop ends, that is precisely the requested sum. For zero, the loop has no steps, so the initial zero is correct.

**Common mistake** — Keep `return` outside the loop. Returning on the first step would give 1 for every positive input.

**Cost** — There are n additions, so time is O(n). The loop only needs the current number and total, so extra space is O(1).

</details>

## 3. Sum only the even numbers

Given a list of integers, return the sum of its even entries. Count repeated entries separately. For `[3, 4, -2, 4, 5]`, return `6`.

<details>
<summary>Show the solution and reasoning</summary>

```python
def sum_even(numbers):
    """Return the sum of all even entries, including repeats."""
    total = 0
    for number in numbers:
        if number % 2 == 0:
            total += number
    return total
```

The previous loop added everything. Here we make a decision before each addition. The `%` operator gives the remainder after division. An even number divides by 2 with remainder zero, including negative even numbers and zero itself. The `==` operator checks equality.

| Entry | Remainder after division by 2 | Action | Total |
| --- | --- | --- | --- |
| 3 | 1 | Skip | 0 |
| 4 | 0 | Add 4 | 4 |
| −2 | 0 | Add −2 | 2 |
| 4 | 0 | Add 4 again | 6 |
| 5 | 1 | Skip | 6 |

Each step either adds the current even entry once or leaves the sum unchanged. This keeps the total equal to the sum of all even entries seen so far. An empty list or a list of odd numbers leaves it at zero.

**Common mistake** — Check the value itself. Its position in the list has no bearing on whether it is even.

**Cost** — For n entries we check n remainders, so time is O(n). We store no separate list of even entries, keeping extra space at O(1).

</details>

## Reading the cost estimates

O(1) means the amount of work or storage stays constant as the input grows. O(n) means the work grows in proportion to n. We count ordinary integer operations as single steps and exclude the input from extra space.

Run `python3 DSA/day-01/solutions.py` from the repository root to check all three functions.
