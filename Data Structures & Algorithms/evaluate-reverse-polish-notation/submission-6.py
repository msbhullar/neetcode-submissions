class Solution:
    def evalRPN(self, tokens: List[str]) -> int:

        st = []

        for i in tokens:
            if i in "+-*/":
                exp1 = st.pop()
                exp2 = st.pop()
                
                if i == '+'  : st.append(exp1 + exp2)
                elif i == '-': st.append(exp2 - exp1)
                elif i == '*': st.append(exp1 * exp2)
                elif i == '/': st.append( int(exp2 / exp1))

            else:
                st.append( int(i) )


        return st.pop()




        