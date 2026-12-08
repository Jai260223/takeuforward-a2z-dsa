\#### `11\_GCD\_Of\_Two\_Numbers/README.md`

```markdown

\# GCD of Two Numbers



\### Problem Statement

Given two positive integers `n1` and `n2`, return their Greatest Common Divisor (GCD).



\### Intuition

By the Euclidean Algorithm, $\\gcd(a, b) = \\gcd(b, a \\bmod b)$. Repeatedly replacing `(n1, n2)` with `(n2, n1 % n2)` shrinks the pair logarithmically until `n2 == 0`, leaving the GCD in `n1`.



\### Approach

1\. Loop `while n2 != 0:`.

2\. Update `n1, n2 = n2, n1 % n2` using simultaneous tuple assignment.

3\. Return `n1`.



\### Solution

```python

class Solution:

&#x20;   def GCD(self, n1, n2):

&#x20;       while n2 != 0:

&#x20;           n1, n2 = n2, n1 % n2

&#x20;       return n1

