
class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        c = sum(nums[:k])
        c1=c
        for i in range(k,len(nums)):
            c += nums[i] - nums[i - k]
            c1 = max(c,c1)
        return c1/k