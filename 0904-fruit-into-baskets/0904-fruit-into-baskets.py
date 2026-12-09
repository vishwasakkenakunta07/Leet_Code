
class Solution:
    def totalFruit(self, fruits: list[int]) -> int:
        d = {}
        left = 0
        maxi = 0

        for right in range(len(fruits)):
            if fruits[right] not in d:
                d[fruits[right]] = 1
            else:
                d[fruits[right]] += 1

            while len(d) > 2:
                d[fruits[left]] -= 1

                if d[fruits[left]] == 0:
                    del d[fruits[left]]

                left += 1

            maxi = max(maxi, right - left + 1)

        return maxi

        



        