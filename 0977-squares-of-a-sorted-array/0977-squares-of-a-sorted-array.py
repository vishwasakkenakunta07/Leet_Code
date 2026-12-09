class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        l = []
        for i in nums:
            l.append(i**2)
        l.sort()
        return l