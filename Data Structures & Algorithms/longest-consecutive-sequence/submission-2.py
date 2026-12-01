class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        my_set = set()
        for i in nums:
            my_set.add(i)

        my_map = {}
        ans = 0
        

        for i in nums:
            temp = i
            curr = 0
            while(temp in my_set):
                if temp in my_map:
                    curr += my_map[temp]
                    break
                else:
                    temp +=1
                    curr +=1

            my_map[i] = curr
            ans = max(ans, curr)

        return ans 

