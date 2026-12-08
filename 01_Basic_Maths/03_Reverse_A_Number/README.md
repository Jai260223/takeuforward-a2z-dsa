\#### `03\_Reverse\_A\_Number/README.md`

```markdown

\# Reverse a Number



\### Problem Statement

Given an integer `n`, return the integer formed by reversing its digits.



\### Intuition

Using modulo (`% 10`) extracts the last digit of `n`, while integer division (`// 10`) removes it. Shifting the reversed number left by multiplying by `10` and adding the extracted digit builds the reversed integer mathematically.



\### Approach

1\. Initialize `rev = 0`.

2\. While `n > 0`, extract `digit = n % 10`, update `rev = rev \* 10 + digit`, and shrink `n //= 10`.

3\. Return `rev`.



\### Solution

```python

class Solution:

&#x20;   def reverseNumber(self, n):

&#x20;       rev = 0

&#x20;       while n > 0:

&#x20;           digit = n % 10

&#x20;           rev = rev \* 10 + digit

&#x20;           n //= 10

&#x20;       return rev

