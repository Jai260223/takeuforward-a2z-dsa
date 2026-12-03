def max_subarray_sum(nums: list[int]) -> int:
    if not nums:
        raise ValueError("nums must be a non-empty list of integers")

    # Best sum of a contiguous subarray ending at the current element
    running_sum = nums[0]
    # Highest subarray sum encountered across all positions so far
    best_sum = nums[0]

    for x in nums[1:]:
        # Either start a new subarray at `x` or extend the previous subarray with `x`
        running_sum = max(x, running_sum + x)
        # Update overall maximum if the current running sum beats it
        best_sum = max(best_sum, running_sum)

    return best_sum


if __name__ == "__main__":
    print(max_subarray_sum([2, 3, 5, -2, 7, -4]))       # 15
    print(max_subarray_sum([-2, -3, -7, -2, -10, -4]))  # -2
