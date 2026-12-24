class Solution:
    def maxSubArray(self, nums: List[int]) -> int:

        summ =0
        ans =nums[0]

        for i in nums:

            summ = max(summ,0)
            summ += i

            ans=max(ans,summ)

        return ans
        