class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        stack = []
        d ={}
        for i in nums2:
            while stack and i > stack[-1]:
                t = stack.pop()
                d[t] = i
            stack.append(i)
        while len(stack) != 0:
            t = stack.pop()
            d[t] = - 1
        res = []
        for i in nums1:
            res.append(d[i])
        return res
