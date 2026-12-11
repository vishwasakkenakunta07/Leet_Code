class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        p = 1
        z = nums.count(0)
        for i in nums:
            if i != 0:
                p *= i
        l = []
        for i in nums:
            if z> 1:
                l.append(0)
            elif z == 1:
                if i == 0:
                    l.append(p)
                else:
                    l.append(0)
            else:
                l.append(p//i)
        return l        