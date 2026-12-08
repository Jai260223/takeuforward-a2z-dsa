\#### `09\_Prime\_Number/README.md`

```markdown

\# Check for Prime Number



\### Problem Statement

Given a positive integer `n`, return `True` if `n` is a prime number, and `False` otherwise.



\### Intuition

A prime number is a natural number greater than `1` with \*\*exactly two\*\* positive divisors: `1` and itself. Collecting all divisors of `n` and verifying `len(ans) == 2` directly tests primality.



\### Approach

1\. Initialize `ans = \[]`.

2\. Iterate `i` from `1` to `n`; append `i` whenever `n % i == 0`.

3\. Return `True` if `len(ans) == 2`, else `False`.



\### Solution

```python

class Solution:

&#x20;   def isPrime(self, n):

&#x20;       ans = \[]

&#x20;       for i in range(1, n + 1):

&#x20;           if n % i == 0:

&#x20;               ans.append(i)

&#x20;       if len(ans) == 2:

&#x20;           return True

&#x20;       else:

&#x20;           return False

