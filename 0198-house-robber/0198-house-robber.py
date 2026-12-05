class Solution:
    def rob(self, nums):
        n = len(nums)
        if n == 1:
            return nums[0]

        dp = [0] * n
        dp[0] = nums[0]
        dp[1] = max(nums[0], nums[1])

        for i in range(2, n):
            rob = nums[i] + dp[i-2]
            skip = dp[i-1]

            dp[i] = max(rob, skip)
        return dp[n-1]     
        