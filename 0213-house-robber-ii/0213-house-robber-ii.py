class Solution(object):
    def rob(self, nums):
        def helper(arr):
            n=len(arr)
            if n==1:
                return arr[0]
            dp=[-1]*n
            dp[0]=arr[0]
            dp[1]=max(arr[0],arr[1])
            for i in range(2,n):
                pick=arr[i]+dp[i-2]
                skip=dp[i-1]
                dp[i]=max(pick,skip)
            return dp[n-1]

        n=len(nums)
        if n==1:
            return nums[0]
        first = helper(nums[0:n-1])
        scnd= helper(nums[1:n])
        return max(first,scnd)

        