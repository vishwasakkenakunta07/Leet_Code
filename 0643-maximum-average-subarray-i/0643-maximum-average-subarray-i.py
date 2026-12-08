
class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        c = sum(nums[:k])
        c2 = c

        for i in range(k, len(nums)):
            c = c - nums[i - k] + nums[i]
            c2 = max(c2, c)

        return c2 / k
