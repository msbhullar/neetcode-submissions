class Solution:
    def generateParenthesis(self, n: int) -> List[str]:

        curr= []
        ans= []
                        
        def fun(opening, closing ):

            if opening <= 0 and closing <= 0:
                #if valid(curr):
                ans.append("".join(curr))
                return 
            if opening > closing:
                return

            if opening:
                curr.append('(')
                fun(opening-1,closing)
                curr.pop()

            if closing:
                curr.append(')')
                fun(opening, closing-1)  
                curr.pop()


        fun(n,n)
        return ans      