class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:

        dp = [-1 for _ in range(amount+1)]
        def fun(i):

            if i == amount:
                return 0

            if i>amount:
                return float('inf')

            if dp[i] == -1:
                mini = float('inf')

                for coin in coins:
                    mini = min(mini, 1 + fun(i+coin))
                dp[i] = mini

            return dp[i]


        ans = fun(0)
        if ans == float('inf'):
            return -1
        return ans

        