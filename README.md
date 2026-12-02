# Majority Element (> n // 2 Occurrences)

Find the element in a list (`nums`) that appears **strictly more than `n // 2` times** (where `n` is the length of `nums`).

## Problem Constraints & Takeaways
- `n == nums.length`
- `1 <= n <= 10^5` — Up to 100,000 elements, so nested loops (`O(n^2)`) risk a **Time Limit Exceeded (TLE)** on large inputs.
- `-10^4 <= nums[i] <= 10^4` — Values fit easily in standard integer types.
- **Majority rule:** Must appear more than half the time (for `n = 5`, `n // 2 = 2`, so at least `3` times).

## Approaches

### 1. Frequency Map (Hash Dictionary)
- **Time Complexity:** `O(n)`
- **Space Complexity:** `O(n)`
- **Idea:** Count how many times each element appears using a dictionary (`dict.get(x, 0) + 1`) and return the first element whose count exceeds `len(nums) // 2`.

### 2. Boyer–Moore Voting Algorithm (Optimal)
- **Time Complexity:** `O(n)`
- **Space Complexity:** `O(1)`
- **Idea:** Maintain a `candidate` and a net vote `count`. Matching elements increment `count`; non-matching elements decrement `count` (canceling out). When `count` drops to `0`, pick the current number as the new `candidate`. Because the true majority element occurs more than `n // 2` times, it survives cancellations.

> **Important Edge Case:** Boyer–Moore's final `count` is a **net surviving vote**, not the total frequency in the list (for example, `2` appears `4` times in `[2, 2, 1, 1, 1, 2, 2]`, while `count` finishes at `1`). If a majority element is **not guaranteed** (for example, `[1, 2, 3, 4]`), run a verification check (`nums.count(candidate) > len(nums) // 2`) and return `-1` if no majority exists.

## Python Implementation

```python
def majority_element(nums: list[int], verify_exists: bool = False) -> int:
    candidate = None
    count = 0

    for num in nums:
        if count == 0:
            candidate = num
            count = 1
        elif num == candidate:
            count += 1
        else:
            count -= 1

    if verify_exists:
        if nums.count(candidate) > len(nums) // 2:
            return candidate
        return -1

    return candidate


if __name__ == "__main__":
    print(majority_element([2, 2, 1, 1, 1, 2, 2]))              # 2
    print(majority_element([1, 2, 3, 4], verify_exists=True)) # -1
```

## Dry Runs

### Dry Run 1: Majority Element Exists (`nums = [2, 2, 1, 1, 1, 2, 2]`)
Initial state before loop: `candidate = None`, `count = 0` (`n = 7`, threshold `> 3`)

| Step | `num` | Condition Matched | `candidate` | `count` | What Happens |
| :---: | :---: | :--- | :---: | :---: | :--- |
| 1 | `2` | `count == 0` | `2` | `1` | No active candidate; `2` becomes candidate with 1 vote. |
| 2 | `2` | `num == candidate` | `2` | `2` | Same number (`2`); increment vote count to `2`. |
| 3 | `1` | `else` (`num != candidate`) | `2` | `1` | `1` cancels out one vote from `2`; count becomes `1`. |
| 4 | `1` | `else` (`num != candidate`) | `2` | `0` | Another `1` cancels out `2`'s last vote; count becomes `0`. |
| 5 | `1` | `count == 0` | `1` | `1` | Count is `0`; `1` becomes the new candidate with 1 vote. |
| 6 | `2` | `else` (`num != candidate`) | `1` | `0` | `2` cancels out `1`'s vote; count drops back to `0`. |
| 7 | `2` | `count == 0` | `2` | `1` | Count is `0`; `2` becomes the new candidate with 1 vote. |

**Result:** Returns `2` (actual occurrences: `4` out of `7`).

### Dry Run 2: No Majority Element (`nums = [1, 2, 3, 4]`, with `verify_exists=True`)
Initial state before loop: `candidate = None`, `count = 0` (`n = 4`, threshold `> 2`)

| Step | `num` | Condition Matched | `candidate` | `count` | What Happens |
| :---: | :---: | :--- | :---: | :---: | :--- |
| 1 | `1` | `count == 0` | `1` | `1` | `1` becomes candidate with 1 vote. |
| 2 | `2` | `else` (`num != candidate`) | `1` | `0` | `2` cancels out `1`'s vote; count becomes `0`. |
| 3 | `3` | `count == 0` | `3` | `1` | Count is `0`; `3` becomes candidate with 1 vote. |
| 4 | `4` | `else` (`num != candidate`) | `3` | `0` | `4` cancels out `3`'s vote; count becomes `0`. |

**Verification:** `nums.count(3)` is `1`, which is not `> 2`, so it returns `-1` instead of a false `3`.
