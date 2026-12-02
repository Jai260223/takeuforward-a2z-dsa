def majority_element_safe(nums):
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

  # Verify before trusting the candidate
  if nums.count(candidate) > len(nums) // 2:
    return candidate
  return -1
