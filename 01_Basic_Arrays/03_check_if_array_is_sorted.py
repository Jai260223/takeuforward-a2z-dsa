"""
Problem: Check if the Array is Sorted I (Ascending / Non-Decreasing)
Time Complexity: O(n)
Auxiliary Space: O(1)
"""


class Solution:
    def arraySortedOrNot(self, arr: list[int], n: int) -> bool:
        for i in range(n - 1):
            if arr[i] > arr[i + 1]:
                return False
        return True


if __name__ == "__main__":
    sol = Solution()
    arr1 = [1, 2, 3, 4, 5]
    arr2 = [5, 4, 6, 7, 8]
    print(f"Input: {arr1} -> Is Sorted: {sol.arraySortedOrNot(arr1, len(arr1))}")
    print(f"Input: {arr2} -> Is Sorted: {sol.arraySortedOrNot(arr2, len(arr2))}")
