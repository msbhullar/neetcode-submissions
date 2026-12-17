class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:

        arr = []
        for i in range(len(points)):
            arr.append(  [ (points[i][0]*points[i][0]) + (points[i][1]*points[i][1]), i ]   )

        arr.sort()

        ans = []
        for i in range(k):
            ans.append( points[arr[i][1]] )

        return ans
