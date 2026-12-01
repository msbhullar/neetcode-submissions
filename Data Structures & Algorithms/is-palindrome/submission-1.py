class Solution:
    def isPalindrome(self, s: str) -> bool:

        start = 0
        end = len(s)-1

        while( start < end):

            if not ( 'a' <= s[start] <= 'z' or 'A' <= s[start] <= 'Z' or '0' <= s[start] <= '9' ):
                start +=1
                continue

            if not ('a' <= s[end] <= 'z' or 'A' <= s[end] <= 'Z' or '0' <= s[end] <= '9' ):
                end -=1
                continue

            if s[start].lower() != s[end].lower():
                return False

            start +=1
            end -=1

    

        return True
        