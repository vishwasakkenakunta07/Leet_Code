class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        maxi = 0
        for i in accounts:
            a = 0
            for j in range(len(i)):
                a += i[j]
            maxi = max(a,maxi)
        return maxi

            

        