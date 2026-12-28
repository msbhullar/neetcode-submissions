class Solution:
    def uniquePaths(self, m: int, n: int) -> int:

        dp = [[-1 for _ in range(n+1)] for _ in range(m+1)]

        def fun(i,j):

            if i<0 or j<0 or i>=m or j>=n:
                return 0

            if i==m-1 and j==n-1:
                return 1

            if dp[i][j]==-1:
                dp[i][j] = fun(i+1,j) + fun(i,j+1)

            return dp[i][j]

        return fun(0,0)
        