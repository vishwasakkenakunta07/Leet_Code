class Solution:
    def numOfSubarrays(self, arr: list[int], k: int, threshold: int) -> int:
        n = len(arr)
        if n <2:
            return arr[0]
        window = sum(arr[:k])
        c = 0
        if window / k >= threshold:
            c += 1
        for i in range(k,n):
            window += arr[i] - arr[i - k]
            if window / k >= threshold:
                c+=1
        return c
