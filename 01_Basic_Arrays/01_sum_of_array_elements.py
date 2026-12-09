"""
Problem: Sum of Array Elements
Time Complexity: O(n)
Auxiliary Space: O(1)
"""


class Solution:
    def sum(self, arr: list[int], n: int) -> int:
        count = 0
        for i in arr:
            count += i
        return count


if __name__ == "__main__":
    sol = Solution()
    arr = [1, 2, 3, 4, 5]
    print(f"Input: {arr} -> Sum: {sol.sum(arr, len(arr))}")
