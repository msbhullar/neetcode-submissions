class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:


        curr = []
        ans = []


        def fun():

            if len(curr) == len(nums):
                ans.append(curr[:])

            
            for i in nums:
                if i not in curr:
                    curr.append(i)
                    fun()
                    curr.pop()

        fun()
        return ans 
        