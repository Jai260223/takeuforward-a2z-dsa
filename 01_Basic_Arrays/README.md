\# Basic Arrays (4/4) — Striver's A2Z DSA Sheet



Complete Python solutions, intuition, step-by-step approaches, and complexity analyses for the \*\*Basic Arrays\*\* module (`01\_Basics/01\_Basic\_Arrays`).



\## 📊 Overview



| # | Problem | File | Approach | Time Complexity | Auxiliary Space |

| :- | :--- | :--- | :--- | :---: | :---: |

| 1 | \*\*Sum of Array Elements\*\* | `01\_sum\_of\_array\_elements.py` | Single-pass accumulator | $O(n)$ | $O(1)$ |

| 2 | \*\*Count of Odd Numbers in Array\*\* | `02\_count\_odd\_numbers\_in\_array.py` | Modulo check (`i % 2 != 0`) | $O(n)$ | $O(1)$ |

| 3 | \*\*Check if the Array is Sorted I\*\* | `03\_check\_if\_array\_is\_sorted.py` | Adjacent element comparison | $O(n)$ | $O(1)$ |

| 4 | \*\*Reverse an Array\*\* | `04\_reverse\_an\_array.py` | In-place Two-Pointer swap | $O(n)$ | $O(1)$ |



\---



\## 1. Sum of Array Elements

\*\*File:\*\* \[`01\_sum\_of\_array\_elements.py`](./01\_sum\_of\_array\_elements.py)



\### Problem Statement

Given an array `arr` of size `n`, find the sum of all elements in the array.



\### Intuition

To compute the total sum, maintain a running accumulator variable initialized to `0` and add each element sequentially in a single pass.



\### Approach

1\. Initialize `count = 0`.

2\. Iterate through each element `i` in `arr` and add it to `count` (`count += i`).

3\. Return `count`.



\### Implementation

```python

class Solution:

&#x20;   def sum(self, arr: list\[int], n: int) -> int:

&#x20;       count = 0

&#x20;       for i in arr:

&#x20;           count += i

&#x20;       return count

```



\### Complexity Analysis

\- \*\*Time Complexity:\*\* $O(n)$ — Visits every element once.

\- \*\*Auxiliary Space:\*\* $O(1)$ — Uses a single accumulator variable.



\---



\## 2. Count of Odd Numbers in Array

\*\*File:\*\* \[`02\_count\_odd\_numbers\_in\_array.py`](./02\_count\_odd\_numbers\_in\_array.py)



\### Problem Statement

Given an array of `n` elements, return the count of odd numbers in the array.



\### Intuition

An integer is odd if dividing it by `2` leaves a non-zero remainder (`i % 2 != 0`). Checking `!= 0` instead of `== 1` guarantees negative odd integers are counted accurately as well.



\### Approach

1\. Initialize `count = 0`.

2\. Loop through every element `i` in `arr`.

3\. If `i % 2 != 0`, increment `count` (`count += 1`).

4\. Return `count`.



\### Implementation

```python

class Solution:

&#x20;   def countOdd(self, arr: list\[int], n: int) -> int:

&#x20;       count = 0

&#x20;       for i in arr:

&#x20;           if i % 2 != 0:

&#x20;               count += 1

&#x20;       return count

```



\### Complexity Analysis

\- \*\*Time Complexity:\*\* $O(n)$ — Single pass through the array.

\- \*\*Auxiliary Space:\*\* $O(1)$ — Constant extra memory.



\---



\## 3. Check if the Array is Sorted I

\*\*File:\*\* \[`03\_check\_if\_array\_is\_sorted.py`](./03\_check\_if\_array\_is\_sorted.py)



\### Problem Statement

Given an array `arr` of size `n`, check whether the array is sorted in ascending (non-decreasing) order. Return `True` if sorted, otherwise `False`.



\### Intuition

Instead of sorting a copy of the array ($O(n \\log n)$ time and $O(n)$ space), we only need to verify that no element is strictly greater than its immediate next neighbor (`arr\[i] > arr\[i + 1]`). \*(Note: In Python, `arr.sort()` sorts in-place and returns `None`, whereas `sorted(arr)` returns a new sorted list.)\*



\### Approach

1\. Loop index `i` from `0` to `n - 2`.

2\. If `arr\[i] > arr\[i + 1]`, the non-decreasing order is broken—immediately return `False`.

3\. If the loop finishes without violations, return `True`.



\### Implementation

```python

class Solution:

&#x20;   def arraySortedOrNot(self, arr: list\[int], n: int) -> bool:

&#x20;       for i in range(n - 1):

&#x20;           if arr\[i] > arr\[i + 1]:

&#x20;               return False

&#x20;       return True

```



\### Complexity Analysis

\- \*\*Time Complexity:\*\* $O(n)$ — At most $n - 1$ comparisons in a single pass.

\- \*\*Auxiliary Space:\*\* $O(1)$ — No extra data structures allocated.



\---



\## 4. Reverse an Array

\*\*File:\*\* \[`04\_reverse\_an\_array.py`](./04\_reverse\_an\_array.py)



\### Problem Statement

Given an array `arr` of size `n`, reverse the elements of the array in-place.



\### Intuition

Allocating a second array to store elements in reverse order takes $O(n)$ extra space. By recognizing that reversal simply swaps symmetrical mirror pairs from the outer edges inward, we can reverse the array completely in-place using two pointers.



\### Approach

1\. Initialize two pointers: `left = 0` (start) and `right = n - 1` (end).

2\. Loop while `left < right`:

&#x20;  - Swap `arr\[left]` and `arr\[right]` in-place.

&#x20;  - Increment `left` (`left += 1`) and decrement `right` (`right -= 1`).

3\. Return `arr` once `left >= right`.



\### Dry Run

\*\*Input:\*\* `arr = \[1, 2, 3, 4, 5]`, `n = 5`

\- \*\*Pass 1:\*\* `left = 0`, `right = 4` → Swap `1` and `5` → `\[5, 2, 3, 4, 1]`

\- \*\*Pass 2:\*\* `left = 1`, `right = 3` → Swap `2` and `4` → `\[5, 4, 3, 2, 1]`

\- \*\*Pass 3:\*\* `left = 2`, `right = 2` → Loop terminates (`left < right` is `False`)



\### Implementation

```python

class Solution:

&#x20;   def reverseArray(self, arr: list\[int], n: int) -> list\[int]:

&#x20;       left = 0

&#x20;       right = n - 1



&#x20;       while left < right:

&#x20;           arr\[left], arr\[right] = arr\[right], arr\[left]

&#x20;           left += 1

&#x20;           right -= 1



&#x20;       return arr

```



\### Complexity Analysis

\- \*\*Time Complexity:\*\* $O(n)$ — Performs $\\lfloor n/2 \\rfloor$ swaps in a single pass.

\- \*\*Auxiliary Space:\*\* $O(1)$ — Reversed in-place with constant extra variables.

