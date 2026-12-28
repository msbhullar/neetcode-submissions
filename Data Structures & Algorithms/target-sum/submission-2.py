class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        dp = {}

        def fun(i, summ):
            if i==len(nums) and summ == target:
                return 1
            if i>=len(nums):
                return 0

            if (i,summ) not in dp:
                dp[(i,summ)] = fun(i+1, summ-nums[i]) + fun(i+1,summ+nums[i])

            return dp[(i,summ)]


        return fun(0,0)
        