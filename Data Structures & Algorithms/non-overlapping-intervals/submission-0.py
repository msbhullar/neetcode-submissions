class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:

        intervals.sort(key = lambda x: x[1])
        ans =0

        my_end = intervals[0][1]

        for start,end in intervals[1:]:

            if my_end > start:
                ans +=1
            else:
                my_end = max(my_end, end)

        return ans 


        