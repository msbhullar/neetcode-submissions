class Solution:
    def countSubstrings(self, s: str) -> int:

        count = 0
        def extend(i,j):
            num = 0
            while i>=0 and j<len(s):
                if s[i] == s[j]:
                    num +=1
                    i -=1
                    j +=1
                else:
                    break
            return num


        for i in range(len(s)):

            if i>0:
                count += extend(i,i) + extend(i-1,i)
            else:
                count += extend(i,i)

        return count



                    