class Solution:
    def insert(self, intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:

        s=[]
        intervals.append(newInterval)
        intervals.sort()
        s.append(intervals[0])
        l=0
        for i in intervals:
            if i[0] <= s[-1][1]:
                s[l][1]=max(i[1],s[l][1])
            else:
                s.append(i)
                l+=1
        return s