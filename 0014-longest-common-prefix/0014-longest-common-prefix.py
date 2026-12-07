class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        if len(strs) == 0:
            return ""
        prefix = min(strs,key=len)
        for i,ch in enumerate(prefix):
            for other in strs:
                if other[i] != ch:
                    return prefix[:i]
        return prefix 
        

            


        