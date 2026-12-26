class Solution:
    def rob(self, nums: List[int]) -> int:

        dp = [-1 for _ in range(len(nums))]
        def fun(i):
            if i>=len(nums):
                return 0
            if dp[i] ==-1:
                dp[i] = max( nums[i]+fun(i+2), fun(i+1))
            return dp[i]

        return fun(0)
        