class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        #kaden's
        n = len(nums)
        #maxi = nums[0]
        # s = 0
        # for i in range(n):
        #     if(s<0):
        #         s = 0
        #     s+=nums[i]
        #     maxi = max(maxi,s)
        # return maxi

        #sliding window
        window_sum = 0
        maxi = nums[0]
        for i in range(n):
            if (window_sum < 0):
                window_sum = 0
            window_sum += nums[i]
            maxi = max(window_sum,maxi)
        return maxi
        



        
        