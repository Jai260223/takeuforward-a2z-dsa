class Solution:
    def isPerfect(self, n: int) -> bool:
        ans = []
        for i in range(1, n + 1):
            if n % i == 0:
                ans.append(i)
        ans.pop()
        s = sum(ans)
        if s == n:
            return True
        else:
            return False
