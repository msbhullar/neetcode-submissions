class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        my_map = {}
        left = 0
        ans= 0

        for right in range(len(s)):

            if s[right] in my_map and my_map[s[right]] >= left:
                left = my_map[s[right]]+1

            ans = max(ans, right-left+1)
            my_map[s[right]] = right

        return ans 

             
        