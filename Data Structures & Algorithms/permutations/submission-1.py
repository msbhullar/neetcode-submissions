class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:


        curr = []
        ans = []

        used = set()


        def fun():

            if len(curr) == len(nums):
                ans.append(curr[:])

            
            for i in nums:
                if i not in used:
                    curr.append(i)
                    used.add(i)
                    fun()
                    curr.pop()
                    used.remove(i)

        fun()
        return ans 
        