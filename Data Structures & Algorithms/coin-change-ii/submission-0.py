class Solution:
    def change(self, amount: int, coins: List[int]) -> int:


        dp = [[-1 for _ in range(amount)] for _ in range(len(coins))]
        def fun(i,amt):

            if i>=len(coins) or amt>amount:
                return 0

            if amt == amount:
                return 1

            if dp[i][amt]==-1:
                dp[i][amt] = fun(i,coins[i]+amt) + fun(i+1,amt)

            return dp[i][amt]

        return fun(0,0)
        