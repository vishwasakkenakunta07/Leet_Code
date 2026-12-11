class Solution:
    def truncateSentence(self, s: str, k: int) -> str:
        res = s.split(" ")
        n = res[:k]
        return " ".join(n)
        