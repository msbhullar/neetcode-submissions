class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:

        dp = [-1 for _ in range(len(cost))]
        def fun(i):

            if i == len(cost):
                return 0
            if i>= len(cost):
                return float('inf')

            if dp[i] ==-1:
                dp[i] =  cost[i] + min(fun(i+1), fun(i+2))
            return dp[i]

        return min (fun(0), fun(1))





            
        