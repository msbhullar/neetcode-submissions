class Solution:
    def letterCombinations(self, digits: str) -> List[str]:

        if digits == "":
            return []
        my_map = {
            '2' : "abc",
            '3' : "def",
            '4' : "ghi",
            '5' : "jkl",
            '6' : "mno",
            '7' : "pqrs",
            '8' : "tuv",
            '9' : "wxyz"
        }


        s = []
        ans = []

        def fun(i):

            if i == len(digits):
                ans.append("".join(s[:]))
                return 

            for ch in my_map[ digits[i] ]:
                s.append(ch)
                fun(i+1)
                s.pop()

            return 


        fun(0)
        return ans 

            

            


        