\#### `12\_LCM\_Of\_Two\_Numbers/README.md`

```markdown

\# LCM of Two Numbers



\### Problem Statement

Given two positive integers `n1` and `n2`, return their Least Common Multiple (LCM).



\### Intuition

Using the identity $\\text{LCM}(n\_1, n\_2) = \\frac{n\_1 \\times n\_2}{\\text{GCD}(n\_1, n\_2)}$, we can compute the GCD via the Euclidean Algorithm and immediately derive the LCM.



\### Approach

1\. Copy `a, b = n1, n2` to preserve original inputs.

2\. Run `while b != 0: a, b = b, a % b` to compute $\\text{GCD}(n\_1, n\_2)$ in `a`.

3\. Return `(n1 // a) \* n2`.



\### Solution

```python

class Solution:

&#x20;   def LCM(self, n1, n2):

&#x20;       a, b = n1, n2

&#x20;       while b != 0:

&#x20;           a, b = b, a % b

&#x20;       return (n1 // a) \* n2

