\#### `10\_Count\_Primes\_Till\_N/README.md`

```markdown

\# Count of Prime Numbers till N



\### Problem Statement

Given an integer `n`, return the total count of prime numbers in the inclusive range `\[1, n]`.



\### Intuition

Checking each candidate `num` from `1` to `n` by collecting its positive divisors and incrementing a counter whenever `len(ans) == 2` counts every prime up to `n`.



\### Approach

1\. Initialize `prime\_count = 0`.

2\. For each `num` in `range(1, n + 1)`, initialize a fresh list `ans = \[]` and collect all `i` in `range(1, num + 1)` where `num % i == 0`.

3\. If `len(ans) == 2`, increment `prime\_count += 1`.

4\. Return `prime\_count`.



\### Solution

```python

class Solution:

&#x20;   def primeUptoN(self, n):

&#x20;       prime\_count = 0

&#x20;       for num in range(1, n + 1):

&#x20;           ans = \[]

&#x20;           for i in range(1, num + 1):

&#x20;               if num % i == 0:

&#x20;                   ans.append(i)

&#x20;           if len(ans) == 2:

&#x20;               prime\_count += 1

&#x20;       return prime\_count

