class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        prefix = 1
        res = [1] * len(nums)
        n = len(nums)
        for i in range(1,len(nums)):
            res[i] = prefix * nums[i -1]
            prefix = res[i]
        suffix = 1
        s = [1] * n
        for i in range(n-2,-1,-1):
            s[i] = suffix * nums[i + 1]
            suffix = s[i]
        for i in range(n):
            res[i] = res[i] * s[i]
        return res
