class Solution:
    def numDecodings(self, s: str) -> int:


        dp = [-1 for _ in range(len(s))]

        def fun(i):

            if i==len(s):
                return 1

            if i>len(s) or s[i] == '0':
                return 0

            if dp[i] == -1:
                if i+1 <len(s):
                    if s[i] == '1' or (s[i]=='2' and s[i+1] in "0123456"):
                        dp[i] =  fun(i+1) + fun(i+2)
                    else:
                        dp[i] = fun(i+1)
                else:
                    dp[i] = fun(i+1)   

            return dp[i]

        return fun(0)