class Solution:
    def compress(self, chars: List[str]) -> int:
        i = 0
        j = 0
        n = len(chars)

        while i < n:
            ch = chars[i]
            count = 0

            while i < n and chars[i] == ch:
                count += 1
                i += 1

            chars[j] = ch
            j += 1

            if count > 1:
                for d in str(count):
                    chars[j] = d
                    j += 1

        return j

            
        