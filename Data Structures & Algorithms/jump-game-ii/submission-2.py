class Solution:
    def jump(self, nums: List[int]) -> int:

        if len(nums)==1:
            return 0
        curr_max = nums[0]
        temp = 0

        steps = 0

        for i in range(len(nums)):

            temp = max(temp, i + nums[i])

            if curr_max >= len(nums)-1:
                return steps+1

            if curr_max == i:
                curr_max = temp
                temp = 0
                steps +=1

        



        