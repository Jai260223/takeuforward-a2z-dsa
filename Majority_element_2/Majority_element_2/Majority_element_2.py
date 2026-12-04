from typing import List


class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        if not nums:
            return []

        candidate_1, candidate_2 = None, None
        count_1, count_2 = 0, 0

        for num in nums:
            if num == candidate_1:
                count_1 += 1
            elif num == candidate_2:
                count_2 += 1
            elif count_1 == 0:
                candidate_1, count_1 = num, 1
            elif count_2 == 0:
                candidate_2, count_2 = num, 1
            else:
                count_1 -= 1
                count_2 -= 1

        result = []
        threshold = len(nums) // 3
        if nums.count(candidate_1) > threshold:
            result.append(candidate_1)
        if candidate_2 != candidate_1 and nums.count(candidate_2) > threshold:
            result.append(candidate_2)

        return result
