class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:


        curr= []
        ans = set() 
        nums.sort()
        
        def fun(i):


            if i>= len(nums):
                ans.add(tuple(curr[:]))
                return 


            fun(i+1)
            curr.append( nums[i] )
            fun(i+1)
            curr.pop()

        fun(0)
        print(list(ans))
        return list(ans)









        