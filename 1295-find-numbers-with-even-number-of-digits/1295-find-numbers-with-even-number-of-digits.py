class Solution:
    def findNumbers(self, nums: list[int]) -> int:
        r = 0
        for i in nums:
            c = 0
            while i>0:
                i = i//10
                c += 1
            if c%2 == 0:
                r+=1
        return r