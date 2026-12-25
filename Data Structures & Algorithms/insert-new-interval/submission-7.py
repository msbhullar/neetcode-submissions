class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:

        if not intervals:
            return [newInterval]

        if newInterval[1] < intervals[0][0]:
            ans = [newInterval]
            for i in intervals:
                ans.append(i)
            return ans 

        if newInterval[0] > intervals[-1][1]:
            ans = []
            for i in intervals:
                ans.append(i)

            ans.append(newInterval)
            return ans 
            

        ans = []

        i=0
        while( i< len(intervals) ):

            if intervals[i][1] < newInterval[0]:
                ans.append(intervals[i])
                i+=1
                
            elif newInterval[1] < intervals[i][0]:
                ans.append(newInterval)
                break
                
            else:
                start = min(newInterval[0], intervals[i][0])
                end =   max(newInterval[1], intervals[i][1])
                i+=1
                while i<len(intervals) and end >= intervals[i][0]:
                    start = min(start, intervals[i][0])
                    end =   max(end, intervals[i][1])
                    i+=1
                ans.append([start, end])
                break

        while( i< len(intervals) ):
            ans.append(intervals[i])
            i+=1

        return ans
        




            

        