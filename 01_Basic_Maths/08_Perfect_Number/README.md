\#### `08\_Perfect\_Number/README.md`

```markdown

\# Check for Perfect Number



\### Problem Statement

Given a positive integer `n`, return `True` if `n` equals the sum of all its proper positive divisors (excluding `n` itself), and `False` otherwise.



\### Intuition

Collecting all divisors of `n` in ascending order guarantees `n` is the final element. Removing `n` via `ans.pop()` leaves only proper divisors, whose sum can be checked against `n`.



\### Approach

1\. Collect all `i` in `range(1, n + 1)` where `n % i == 0` into `ans`.

2\. Remove `n` itself using `ans.pop()`.

3\. Compute `s = sum(ans)` and return `s == n`.



\### Solution

```python

class Solution:

&#x20;   def isPerfect(self, n: int) -> bool:

&#x20;       ans = \[]

&#x20;       for i in range(1, n + 1):

&#x20;           if n % i == 0:

&#x20;               ans.append(i)

&#x20;       ans.pop()

&#x20;       s = sum(ans)

&#x20;       if s == n:

&#x20;           return True

&#x20;       else:

&#x20;           return False

