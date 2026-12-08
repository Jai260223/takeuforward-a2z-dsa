class Solution:
    def largestDigit(self, n):
        lst = [i for i in str(n)]
        initial = lst[0]
        for i in lst:
            if i > initial:
                initial = i
        return int(initial)
