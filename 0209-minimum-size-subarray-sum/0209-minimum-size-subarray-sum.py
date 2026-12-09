class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        left = 0
        s = 0
        min_len = float('inf')
        for r  in range(len(nums)):
            s += nums[r]
            while s >= target:
                length = r-left+1
                min_len = min(length,min_len)
                s -= nums[left]
                left += 1
        if min_len == float('inf'):
            return 0
        return min_len
        