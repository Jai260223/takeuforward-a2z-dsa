\# Count all Digits of a Number



\### Problem Statement

Given an integer `n`, return the total number of digits present in `n`.



\### Intuition

Converting the integer `n` into its string representation turns each digit into an individual character. Taking the length of that string directly gives the total digit count in constant-effort Python syntax.



\### Approach

1\. Convert `n` to a string using `str(abs(n))` (handling negative integers cleanly).

2\. Return `len(str(abs(n)))`.



\### Solution

```python

class Solution:

&#x20;   def countDigit(self, n):

&#x20;       return len(str(abs(n)))

