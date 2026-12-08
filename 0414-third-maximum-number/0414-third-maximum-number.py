class Solution:
    def thirdMax(self, nums: list[int]) -> int:
        s = set(nums)
        if len(s)<3:
            return max(s)
        else:
            c = 0
            for i in range(3):
                m = max(s)
                s.remove(m)
            return m