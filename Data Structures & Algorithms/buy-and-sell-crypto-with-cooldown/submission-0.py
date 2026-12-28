class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        dp= [[-1 for _ in range(2)]for _ in range(len(prices))]
        def fun(is_bought, i):

            if i>=len(prices):
                return 0

            if dp[i][is_bought]==-1:
                if is_bought:
                    dp[i][is_bought] = max( prices[i]+ fun(False, i+2), fun(True, i+1) )

                else:
                    dp[i][is_bought] = max( fun(True,i+1)-prices[i], fun(False,i+1) )

            return dp[i][is_bought]

        return fun(False, 0)


        