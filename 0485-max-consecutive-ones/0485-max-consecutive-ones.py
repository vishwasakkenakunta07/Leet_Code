class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        c = 0
        c1 = 0
        for i in nums:
            if(i == 1):
                c += 1
            else:
                c = 0
            if c > c1:
                c1 = c
        return c1

        