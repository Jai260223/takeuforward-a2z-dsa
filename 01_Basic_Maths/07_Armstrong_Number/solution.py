class Solution:
    def isArmstrong(self, n):
        lst = [i for i in str(n)]
        power = len(lst)
        total = 0
        for i in lst:
            total += int(i) ** power
        return total == n
