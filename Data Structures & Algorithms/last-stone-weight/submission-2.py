class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:

        if len(stones) == 0:
            return 0
        for i in range(len(stones)):
            stones[i] = -stones[i]
        heapq.heapify(stones)
        print(stones)

        while(len(stones)>1):

            stone1 = heapq.heappop(stones)
            stone2 = heapq.heappop(stones)

            if stone1!=stone2:
                heapq.heappush(stones, -(abs(stone1-stone2)))

            print (stones)

        if stones:
            return abs(stones[0])

        return 0
        