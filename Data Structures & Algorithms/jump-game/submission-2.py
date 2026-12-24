class Solution:
    def canJump(self, nums: List[int]) -> bool:


        max_len = 0
        for i in range(len(nums)):

            if max_len>= len(nums)-1:
                return True

            if i > max_len:
                return False

            max_len = max(max_len, nums[i]+i)

        return False


        