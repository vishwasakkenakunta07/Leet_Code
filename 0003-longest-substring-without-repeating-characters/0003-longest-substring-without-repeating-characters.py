class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = ""
        maxi = 0
        for i in s:
            if i not in l:
                l += i
            else:
                l = l[l.index(i) + 1:] + i
            maxi = max(maxi,len(l))
        return maxi
        