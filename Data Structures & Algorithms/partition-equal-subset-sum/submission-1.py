class Solution:
    def canPartition(self, nums: List[int]) -> bool:


        dp = [[ -1 for _ in range(sum(nums))] for _ in range(len(nums))]
        def fun (summ, i):

            if i>= len(nums):
                if summ == (sum(nums)-summ):
                    return True
                return False

            if dp[i][summ] == -1:
                dp[i][summ] = (fun(summ+nums[i], i+1) or fun(summ, i+1))

            return dp[i][summ]

        return fun(0,0)
        