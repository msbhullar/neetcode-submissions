class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        my_set = set()
        for i in nums:
            my_set.add(i)

        
        ans = 0
        for i in my_set:

            if i-1 in my_set:
                continue
            
            curr = 1
            val = i+1

            while(val in my_set):
                val +=1
                curr+=1

            ans = max(ans, curr)

        return ans 