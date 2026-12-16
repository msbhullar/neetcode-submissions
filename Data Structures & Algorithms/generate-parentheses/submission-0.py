class Solution:
    def generateParenthesis(self, n: int) -> List[str]:

        curr= []
        ans= []

        def valid(curr):
            my_st = []
            for i in curr:
                print(my_st)
                if i == '(':
                    my_st.append(i)

                else:
                    if my_st and my_st[-1] == '(':
                        my_st.pop()
                    else:
                        return False

            if my_st:
                return False
            return True
                        
        def fun(opening, closing ):

            if opening <= 0 and closing <= 0:
                print(curr[:])
                if valid(curr):
                    ans.append("".join(curr[:]))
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