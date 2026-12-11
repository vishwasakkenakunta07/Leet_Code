class Solution:
    def rotateString(self, s: str, goal: str) -> bool:
        k = s+s

        return (goal in k and len(goal) == len(s)) 
        