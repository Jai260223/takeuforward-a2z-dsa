\#### `06\_Factorial\_Of\_A\_Number/README.md`

```markdown

\# Factorial of a Given Number



\### Problem Statement

Given a non-negative integer `n`, return its factorial $n!$.



\### Intuition

$n!$ decomposes naturally into $n \\times (n - 1)!$ until reaching the base cases $0! = 1$ and $1! = 1$.



\### Approach

1\. \*\*Base Case:\*\* If `n <= 1`, return `1`.

2\. \*\*Recursive Step:\*\* Return `n \* self.factorial(n - 1)`.



\### Solution

```python

class Solution:

&#x20;   def factorial(self, n):

&#x20;       if n <= 1:

&#x20;           return 1

&#x20;       return n \* self.factorial(n - 1)

