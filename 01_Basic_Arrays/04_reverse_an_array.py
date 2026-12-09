"""
Problem: Reverse an Array (In-Place Two-Pointer Technique)
Time Complexity: O(n)
Auxiliary Space: O(1)
"""


class Solution:
    def reverseArray(self, arr: list[int], n: int) -> list[int]:
        left = 0
        right = n - 1

        while left < right:
            arr[left], arr[right] = arr[right], arr[left]
            left += 1
            right -= 1

        return arr


if __name__ == "__main__":
    sol = Solution()
    arr = [1, 2, 3, 4, 5]
    print(f"Original: {arr}")
    print(f"Reversed: {sol.reverseArray(arr, len(arr))}")
