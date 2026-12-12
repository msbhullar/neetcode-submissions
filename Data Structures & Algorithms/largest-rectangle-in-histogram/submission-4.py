class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:

        st = []
        ans = 0
        heights.append(0)
        for i in range(len(heights)):
            need_indx = i
            while(st and heights[i] < st[-1][0]):
                curr_h, curr_indx = st.pop()
                need_indx = curr_indx
                ans = max(ans, curr_h*(i-curr_indx))

            st.append([heights[i], need_indx])

        return ans 
        