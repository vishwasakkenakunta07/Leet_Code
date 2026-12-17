class Solution:
    def reversePrefix(self, word: str, ch: str) -> str:
        index = word.find(ch)
        if index == -1:
            return word

        first = word[:index+1]
        second = word[index+1:]

        first = first[::-1]
        return first + second

        