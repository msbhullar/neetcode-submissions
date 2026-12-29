class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:

        if len(s1) + len(s2) != len(s3):
            return False

        dp = [ [ None for _ in range(len(s2)+1)] for _ in range(len(s1)+1) ]
        def fun(i,j):

            k = i+j
            if k>len(s3)-1: 
                if j>len(s2)-1 and i>len(s1)-1:
                    return True
                else:
                    return False

            if dp[i][j] != None:
                return dp[i][j]

            ans = False

            if j<len(s2) and s3[k] == s2[j]:
                ans = ans or fun(i,j+1)

            if i<len(s1) and s3[k] == s1[i]:
                ans = ans or fun(i+1,j)

            dp[i][j] = ans
            return dp[i][j]

        return fun(0,0)

                
        