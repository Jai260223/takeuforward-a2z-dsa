class Solution:
    def primeUptoN(self, n):
        prime_count = 0
        for num in range(1, n + 1):
            ans = []
            for i in range(1, num + 1):
                if num % i == 0:
                    ans.append(i)
            if len(ans) == 2:
                prime_count += 1
        return prime_count
