from functools import lru_cache
class Solution:
    def climbStairs(self, n: int) -> int:

        dp = [-1 for _ in range(n)]

        def fun(i):
            if i>n:
                return 0
            if i == n:
                return 1

            if dp[i]== -1:
                dp[i]=  fun(i+1) + fun(i+2)

            return dp[i]

        return fun(0)
        