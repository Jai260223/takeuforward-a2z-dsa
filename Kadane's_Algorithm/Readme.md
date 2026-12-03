# Kadane's Algorithm — Maximum Subarray Sum

Find the largest sum of a **non-empty contiguous subarray** in an integer array in **O(n)** time and **O(1)** space.

---

## Problem Statement

Given an integer array `nums`, return the largest sum of any contiguous, non-empty slice of elements within `nums`.

### Examples

* **Example 1**
  * **Input:** `nums = [2, 3, 5, -2, 7, -4]`
  * **Output:** `15`
  * **Subarray:** `[2, 3, 5, -2, 7]` (indices `0` to `4`)

* **Example 2**
  * **Input:** `nums = [-2, -3, -7, -2, -10, -4]`
  * **Output:** `-2`
  * **Subarray:** `[-2]` (index `0` or index `3`; because the subarray must be non-empty, a single least-negative element wins)

---

## Core Idea

Instead of checking every possible subarray slice, walk through the array once from left to right and track two values:

* `running_sum`: The maximum sum of a contiguous subarray that **ends at the current element `x`**. At each step, choose the larger of starting fresh at `x` or extending the previous slice (`max(x, running_sum + x)`).
* `best_sum`: The highest `running_sum` seen across the entire array so far (`max(best_sum, running_sum)`).

A negative number in the middle is kept in `running_sum` only while `running_sum + x` stays larger than `x` alone—for example, keeping `-2` in `[2, 3, 5, -2, 7]` drops the running sum from `10` to `8`, which then bridges into `7` to reach `15`.

---

## Python Implementation

```python
def max_subarray_sum(nums: list[int]) -> int:
    if not nums:
        raise ValueError("nums must be a non-empty list of integers")

    running_sum = nums[0]
    best_sum = nums[0]

    for x in nums[1:]:
        running_sum = max(x, running_sum + x)
        best_sum = max(best_sum, running_sum)

    return best_sum


if __name__ == "__main__":
    print(max_subarray_sum([2, 3, 5, -2, 7, -4]))       # 15
    print(max_subarray_sum([-2, -3, -7, -2, -10, -4]))  # -2
