class Solution:
    def countOddDigit(self, n):
        count = 0
        for ch in str(abs(n)):
            if int(ch) % 2 != 0:
                count += 1
        return count
