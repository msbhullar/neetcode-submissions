from functools import lru_cache
class Solution:
    def climbStairs(self, n: int) -> int:

        @lru_cache()
        def fun(i):
            if i>n:
                return 0
            if i == n:
                return 1

            return fun(i+1) + fun(i+2)

        return fun(0)
        