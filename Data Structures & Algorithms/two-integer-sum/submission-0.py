class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:


        my_map = {}
        for i in range(len(nums)):

            needed = target - nums[i]
            if needed in my_map:
                return [my_map[needed], i]

            my_map[nums[i]] = i 



        