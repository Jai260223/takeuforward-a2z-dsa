"""
Problem: Count of Odd Numbers in Array
Time Complexity: O(n)
Auxiliary Space: O(1)
"""


class Solution:
    def countOdd(self, arr: list[int], n: int) -> int:
        count = 0
        for i in arr:
            if i % 2 != 0:
                count += 1
        return count


if __name__ == "__main__":
    sol = Solution()
    arr = [1, 2, 1, 1, 5, 1]
    print(f"Input: {arr} -> Odd Count: {sol.countOdd(arr, len(arr))}")
