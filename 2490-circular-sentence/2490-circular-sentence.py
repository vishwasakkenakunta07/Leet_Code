class Solution:
    def isCircularSentence(self, sentence: str) -> bool:
        a = sentence.split(" ")

        for i in range(len(a)):
            if a[i][-1] != a[(i+1) % len(a)][0]:
                return False

        return True