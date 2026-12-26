class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        
        curr_max = nums[0]
        curr_min = nums[0]
        result = nums[0]

        for i in range(1, len(nums)):

            temp = [curr_max*nums[i], curr_min*nums[i], nums[i]]
            curr_min = min(temp)
            curr_max = max(temp)

            result = max(result, curr_max)

        return result