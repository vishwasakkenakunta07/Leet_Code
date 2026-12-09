class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        l = []
        for i in range(len(nums)):
            a = nums[i] * nums[i]
            l.append(a)
            i += 1
            l.sort()
        return l