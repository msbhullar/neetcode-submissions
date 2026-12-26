class Solution:
    def rob(self, nums: List[int]) -> int:

        if len(nums) ==1:
            return nums[0]
        def fun(i):

            if i>= len(nums):
                return 0

            if dp[i] ==-1:
                dp[i] = max(nums[i] + fun(i+2), fun(i+1))

            return dp[i]


        dp = [-1 for _ in range(len(nums))]
        ans1 = fun(1)

        nums.pop()
        dp = [-1 for _ in range(len(nums))]
        ans2 = fun(0)

        return max(ans1,ans2)
        