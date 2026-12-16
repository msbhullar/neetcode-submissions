class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:

        ans = []
        curr= []

        def fun(i):

            if i ==len(nums):
                ans.append(curr[:])
                return 

            fun(i+1)

            curr.append(nums[i])
            fun(i+1)
            curr.pop()

        fun(0)
        return ans 


        
        

            

        