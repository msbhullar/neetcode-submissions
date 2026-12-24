class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:

        
        ans = [-float('inf'), -float('inf'), -float('inf')]

        for i,j,k in triplets:

            if i > target[0] or j > target[1] or k > target[2]:
                continue

            ans = [max(ans[0], i), max(ans[1], j), max(ans[2], k)]
            #print (ans)
            if ans == target:
                return True

        return False

        