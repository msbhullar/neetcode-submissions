class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:

        curr = []
        ans= []

        def fun(summ, i):

            if summ == target:
                ans.append(curr[:])
                return 

            if i >= len(nums) or summ > target:
                return

            fun(summ, i+1)

            curr.append(nums[i])
            fun(summ+nums[i], i)
            curr.pop()


        fun(0,0)
        return ans    