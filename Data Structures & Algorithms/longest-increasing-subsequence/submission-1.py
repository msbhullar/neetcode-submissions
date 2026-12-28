class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:

        dp = [[-1 for _ in range(len(nums))] for _ in range(len(nums))]
        def fun(i,j):

            if i>= len(nums):
                return 0

            if dp[i][j] == -1:
                if j==-1 or nums[j]<nums[i]:
                    dp[i][j] = max(fun(i+1,j), 1 + fun(i+1,i) )
                else:   
                    dp[i][j] = fun(i+1,j)

            return dp[i][j]

        return fun(0,-1)



                

        