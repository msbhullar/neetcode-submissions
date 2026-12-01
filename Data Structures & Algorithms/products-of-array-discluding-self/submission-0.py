class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        prefix = []
        curr = 1
        for i in nums:
            prefix.append(curr)
            curr *= i
        #print(prefix)

        suffix = []
        curr = 1
        for i in nums[::-1]:
            suffix.append(curr)
            curr *= i

        suffix = suffix[::-1]
        #print (suffix)


        ans = []

        for i in range(len(nums)):
            ans.append(prefix[i] * suffix[i])

        return ans 

        
        