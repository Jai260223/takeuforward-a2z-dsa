\---



\#### `02\_Count\_Odd\_Digits/README.md`

```markdown

\# Count Number of Odd Digits in a Number



\### Problem Statement

Given an integer `n`, return the count of odd digits present in `n`.



\### Intuition

By inspecting each digit of `n` individually and checking whether `digit % 2 != 0`, we can count how many digits are odd without altering the original number.



\### Approach

1\. Convert `abs(n)` into a string so each digit can be iterated over.

2\. Initialize `count = 0`.

3\. Loop through each character `ch`, cast to `int(ch)`, and increment `count` whenever `int(ch) % 2 != 0`.

4\. Return `count`.



\### Solution

```python

class Solution:

&#x20;   def countOddDigit(self, n):

&#x20;       count = 0

&#x20;       for ch in str(abs(n)):

&#x20;           if int(ch) % 2 != 0:

&#x20;               count += 1

&#x20;       return count

