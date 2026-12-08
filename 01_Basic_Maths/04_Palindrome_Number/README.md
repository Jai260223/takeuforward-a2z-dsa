\#### `04\_Palindrome\_Number/README.md`

```markdown

\# Palindrome Number



\### Problem Statement

Given an integer `n`, return `True` if `n` reads the same forward and backward, and `False` otherwise.



\### Intuition

A palindrome remains unchanged when reversed. Comparing the reversed integer against the original value directly verifies whether `n` is a palindrome.



\### Approach

1\. Save a copy `original = n` and initialize `rev = 0`.

2\. Reverse `n` digit by digit using `% 10` and `// 10`.

3\. Return `rev == original`.



\### Solution

```python

class Solution:

&#x20;   def isPalindrome(self, n):

&#x20;       if n < 0:

&#x20;           return False

&#x20;       original = n

&#x20;       rev = 0

&#x20;       while n > 0:

&#x20;           rev = rev \* 10 + (n % 10)

&#x20;           n //= 10

&#x20;       return rev == original

