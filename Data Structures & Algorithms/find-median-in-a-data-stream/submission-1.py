class MedianFinder:

    def __init__(self):

        self.min_q= []
        self.max_q= []
        

    def addNum(self, num: int) -> None:

        heapq.heappush(self.max_q, -num)
        heapq.heappush(self.min_q, -heapq.heappop(self.max_q))

        if len(self.min_q) > len(self.max_q):
            heapq.heappush(self.max_q, -heapq.heappop(self.min_q))
        

    def findMedian(self) -> float:
        if (len(self.min_q) == len(self.max_q) ):
            return (self.min_q[0] + (-(self.max_q[0])) )/2
        
        return -self.max_q[0]
        
        