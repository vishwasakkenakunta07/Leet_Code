class Solution:
    def removeTrailingZeros(self, num: str) -> str:
        i = int(num)
        while i%10 == 0:
            i = i//10
        return str(i)