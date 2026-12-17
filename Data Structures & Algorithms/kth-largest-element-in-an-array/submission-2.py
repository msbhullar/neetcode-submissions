class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:

        k = len(nums)-k+1
        heapq.heapify(nums)

        ans = -1
        for i in range(k):
            ans = heapq.heappop(nums)

        return  ans
        

