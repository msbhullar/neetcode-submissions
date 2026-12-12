class Solution:
    def dailyTemperatures(self, temp: List[int]) -> List[int]:

        st = []
        ans = [0]*len(temp)

        for i in range(len(temp)):
            while(st and st[-1][0] < temp[i]):
                value, indx = st.pop()
                ans[indx] = i-indx

            st.append([temp[i], i])

        return ans 



        
        