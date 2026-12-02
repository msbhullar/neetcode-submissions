class Solution:
    def trap(self, heights: List[int]) -> int:

        max_left = [heights[0]]
        for i in heights[1:]:
            max_left.append(max(max_left[-1], i))
        #print(max_left)

        max_right = [heights[-1]]
        for i in heights[-2::-1]:
            max_right.append(max(max_right[-1], i))

        max_right = max_right[::-1]
        #print(max_right)

        ans =0
        for i in range(len(heights)):
            min_h = min(max_left[i], max_right[i])
            ans += max(0, min_h - heights[i])

        return ans 


        