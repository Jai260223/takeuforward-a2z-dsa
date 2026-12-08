\#### `07\_Armstrong\_Number/README.md`

```markdown

\# Check if the Number is Armstrong



\### Problem Statement

Given an integer `n`, return `True` if `n` equals the sum of its digits each raised to the total number of digits, and `False` otherwise.



\### Intuition

Extracting the digits into a list gives the exact digit count `power = len(lst)`. Summing `int(i) \*\* power` across all digits and comparing against `n` verifies the Armstrong property for any digit length.



\### Approach

1\. Unpack `lst = \[i for i in str(n)]` and store `power = len(lst)`.

2\. Accumulate `total += int(i) \*\* power` across all digits.

3\. Return `total == n`.



\### Solution

```python

class Solution:

&#x20;   def isArmstrong(self, n):

&#x20;       lst = \[i for i in str(n)]

&#x20;       power = len(lst)

&#x20;       total = 0

&#x20;       for i in lst:

&#x20;           total += int(i) \*\* power

&#x20;       return total == n

