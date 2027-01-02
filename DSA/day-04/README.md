# Day 4 · Digits and place value

2 January 2027 · Beginner · [Learning path](../../README.md) · [Python solutions and tests](solutions.py)

The number 507 is **50 tens plus 7 ones**. In Python, `507 // 10` gives 50 and `507 % 10` gives 7. Today we use that split to read a number one digit at a time, without converting it to text.

Try each example before opening the solution. For the cost estimates, d is the number of decimal digits. We count each integer operation as one step and each integer as one storage slot, as in [Day 1](../day-01/README.md). Very large Python integers can take more time and space.

## 10. Find the last digit

Given an integer, return its rightmost decimal digit, ignoring the sign. For example, `last_digit(-507)` returns `7`.

<details>
<summary>Show the solution and reasoning</summary>

```python
def last_digit(number):
    """Return the ones digit, ignoring the sign."""
    return abs(number) % 10
```

1. Use `abs` to remove the sign. The digits of −507 and 507 are the same.
2. Divide the magnitude by 10 and keep the remainder with `% 10`.

**Dry run.** For −507, the magnitude is 507. There are 50 complete tens in 507, leaving 7 units. The function returns 7.

**Why it works.** Every place except the ones place contributes a multiple of ten. Only the ones digit survives when we take the remainder.

**Watch out.** In Python, `-507 % 10` gives 3. Take the absolute value first. Zero and all multiples of ten have last digit 0.

**Cost.** O(1) time and O(1) extra space for one absolute value and one remainder.

</details>

## 11. Sum the digits of an integer

Given an integer, return the sum of its decimal digits, ignoring the sign. Use arithmetic and a loop. For example, `digit_sum(-507)` returns `12`.

<details>
<summary>Show the solution and reasoning</summary>

```python
def digit_sum(number):
    """Add the decimal digits of the magnitude."""
    remaining = abs(number)
    total = 0
    while remaining > 0:
        digit = remaining % 10
        total += digit
        remaining //= 10
    return total
```

1. Start with the magnitude and a total of zero.
2. While digits remain, read the last digit with `% 10` and add it to the total.
3. Remove that digit with `remaining //= 10`. This is shorthand for `remaining = remaining // 10`. Repeat until zero remains.

**Dry run for −507**

| Before | Last digit | New total | Remaining |
| --- | --- | --- | --- |
| 507 | 7 | 0 + 7 = 7 | 50 |
| 50 | 0 | 7 + 0 = 7 | 5 |
| 5 | 5 | 7 + 5 = 12 | 0 |

**Why it works.** After each step, the total contains exactly the digits removed so far, added together. Each step removes one digit, so the final total includes every digit exactly once.

**Watch out.** A zero digit in the middle still takes a turn. Stop when the whole remaining number is zero. For input 0, the loop runs zero times and returns 0. Use integer division `//` because ordinary division `/` would leave a fraction.

**Cost.** O(d) time for one pass through d digits and O(1) extra space for a fixed number of variables.

</details>

## 12. Reverse an integer and keep its sign

Given an integer, reverse its decimal digits using arithmetic. Restore its original sign and drop any leading zeros in the result. For example, `reverse_integer(-5070)` returns `-705`.

<details>
<summary>Show the solution and reasoning</summary>

```python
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
```

1. Keep the original number for the sign check. Work on its magnitude and start the result at zero.
2. Read the rightmost digit. Multiply the result by 10 to move its digits one place left, then put the new digit in the vacant ones place.
3. Remove the digit from the input and repeat. Restore the sign once at the end.

**Dry run for −5070**

| Before | Digit | New result | Remaining |
| --- | --- | --- | --- |
| 5070 | 0 | 0 × 10 + 0 = 0 | 507 |
| 507 | 7 | 0 × 10 + 7 = 7 | 50 |
| 50 | 0 | 7 × 10 + 0 = 70 | 5 |
| 5 | 5 | 70 × 10 + 5 = 705 | 0 |

The original number was negative, so return −705.

**Why it works.** We read from right to left and append each digit to the result in that order. The first digit removed becomes the first digit of the reversed sequence.

**Watch out.** Skipping every zero would produce −75. The first zero disappears naturally because it leads the result, but the internal zero moves 7 into the tens place. Zero returns 0 and a single digit keeps its value and sign.

**Cost.** O(d) time for d digit removals and O(1) extra space for the running result and a few other integers.

</details>

Run `python3 DSA/day-04/solutions.py` from the repository root to check all 16 examples.
