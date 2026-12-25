"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:

         starts = [i.start for i in intervals]
         ends =   [i.end for i in intervals]

         starts.sort()
         ends.sort()

         i,j,n,ans =0, 0, len(intervals), 0

         #print(starts)
         #print(ends)

         while(i<n):
            #print(i, " and ", j)
            if starts[i] < ends[j]:
                ans +=1
                #print("IF", ans)

            else:
                j +=1
                #print("Pass")

            i+=1

         return ans 

        