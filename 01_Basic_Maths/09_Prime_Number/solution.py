class Solution:
    def isPrime(self, n):
        ans = []
        for i in range(1, n + 1):
            if n % i == 0:
                ans.append(i)
        if len(ans) == 2:
            return True
        else:
            return False
