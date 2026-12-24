class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:

        

        ans = triplets[0]

        for i in triplets:
            if sum(ans) > sum( i ):
                ans = i

        for i,j,k in triplets:
            #print("ans = ", ans)
            if ans == target:
                return True

            curr_i = max(i,ans[0])
            curr_j = max(j,ans[1])
            curr_k = max(k,ans[2])

            if curr_i <= target[0] and curr_j <= target[1] and curr_k <= target[2]:
                ans = [curr_i, curr_j, curr_k]

            #print("ans = ", ans)

        return ans == target

        