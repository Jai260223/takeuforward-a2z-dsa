\#### `05\_Largest\_Digit\_In\_Number/README.md`

```markdown

\# Return the Largest Digit in a Number



\### Problem Statement

Given a non-negative integer `n`, return the largest single digit present in `n`.



\### Intuition

Unpacking the integer into a list of digit characters lets us initialize a baseline maximum with the first digit and update it during a single linear pass whenever a strictly larger digit appears.



\### Approach

1\. Convert `n` to a list of digit characters: `lst = \[i for i in str(n)]`.

2\. Set `initial = lst\[0]`.

3\. Loop through `lst`; whenever `i > initial`, update `initial = i`.

4\. Return `int(initial)`.



\### Solution

```python

class Solution:

&#x20;   def largestDigit(self, n):

&#x20;       lst = \[i for i in str(n)]

&#x20;       initial = lst\[0]

&#x20;       for i in lst:

&#x20;           if i > initial:

&#x20;               initial = i

&#x20;       return int(initial)

