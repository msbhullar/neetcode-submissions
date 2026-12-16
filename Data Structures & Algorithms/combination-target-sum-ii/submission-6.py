class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:

        curr = []
        ans=  []
        candidates.sort(reverse = True)
        summ= 0

        def fun(i):

            nonlocal summ
            if summ == target:
                ans.append(curr[:])
                return

            if i >= len(candidates) or summ > target:
                return


            curr.append(candidates[i])
            summ += candidates[i]
            fun(i+1)
            summ -= candidates[i]
            curr.pop()

            j = i+1
            while j < len(candidates) and candidates[j] == candidates[j-1]:
                j+=1

            fun(j)


        fun(0)
        return ans 
        