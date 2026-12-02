class Solution:
    def maxArea(self, heights: List[int]) -> int:

        left = 0
        right = len(heights)-1
        ans = 0
        
        while(left<right):
            if heights[left] < heights[right]:
                ans = max(ans, (heights[left]*(right-left)))
                left +=1
            else:
                ans = max(ans, (heights[right]*(right-left)))
                right -=1

        return ans 


        