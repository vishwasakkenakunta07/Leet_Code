class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        # for i in range(len(nums)):
        #     l = sum(nums[:i])
        #     r = sum(nums[i+1:])
        #     if l == r:
        #         return i
        # return -1
        total = sum(nums)
        left = 0
        for i in range(len(nums)):
            right = total - left - nums[i]
            if left == right:
                return i
            left += nums[i]
        return -1
         
        