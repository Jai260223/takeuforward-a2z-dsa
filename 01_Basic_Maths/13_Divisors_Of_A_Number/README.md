\#### `13\_Divisors\_Of\_A\_Number/README.md`

```markdown

\# Divisors of a Number



\### Problem Statement

Given a positive integer `n`, return a list of all positive divisors of `n` in ascending order.



\### Intuition

Iterating sequentially from `1` through `n` and recording every integer `i` where `n % i == 0` collects all divisors naturally in ascending order.



\### Approach

1\. Initialize `ans = \[]`.

2\. Loop `i` from `1` to `n` (`range(1, n + 1)`).

3\. Whenever `n % i == 0`, append `i` to `ans`.

4\. Return `ans`.



\### Solution

```python

class Solution:

&#x20;   def divisors(self, n):

&#x20;       ans = \[]

&#x20;       for i in range(1, n + 1):

&#x20;           if n % i == 0:

&#x20;               ans.append(i)

&#x20;       return ans

