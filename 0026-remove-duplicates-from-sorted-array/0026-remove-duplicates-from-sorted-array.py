class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        # nums[:] = sorted(set(nums))
        # return len(nums)
        n = len(nums)
        start = 0
        for i in range(len(nums)):
            if nums[i] != nums[start]:
                start += 1
                nums[i],nums[start] = nums[start],nums[i]
        return start + 1