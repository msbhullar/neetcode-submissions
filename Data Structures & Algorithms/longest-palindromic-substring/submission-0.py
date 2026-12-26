class Solution:
    def longestPalindrome(self, s: str) -> str:

        ans = 0
        ans_str = ""

        def extend(i,j):

            while(i>=0 and j<len(s)):
                if s[i]==s[j]:
                    i -=1
                    j +=1
                else:
                    return s[i+1:j]
            return s[i+1:j]

        
        for i in range( len(s) ):
            if i>0 and s[i] == s[i-1]:
                curr = extend(i-1,i)
                if ans < len(curr):
                    ans= len(curr)
                    ans_str = curr

            curr = extend(i,i)
            if ans < len(curr):
                ans= len(curr)
                ans_str = curr

        return ans_str 


        