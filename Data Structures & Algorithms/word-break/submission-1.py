class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        
        dp = [[ None for _ in range(len(s)+1)] for _ in range(len(s)+1)]
        def fun(pre,curr):

            if pre == len(s) and curr == len(s):
                return True
            if curr>len(s) or pre>len(s):
                return False

            if dp[pre][curr] == None:
                curr_word = s[pre:curr+1]
                if curr_word in wordDict:
                    dp[pre][curr] = fun(curr+1,curr+1) or fun(pre, curr+1)

                else:
                    dp[pre][curr] = fun(pre, curr+1)

            return dp[pre][curr]

        #print(fun(0,0))

        return fun(0,0)

            

                
        