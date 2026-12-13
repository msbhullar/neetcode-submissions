class Solution:
    def findDuplicate(self, nums: List[int]) -> int:


        def fun(n):

            curr_cnt = 0
            for i in nums:
                if i <= n:
                    curr_cnt +=1

            if curr_cnt > n:
                return True

            return False



        left = 1
        right = len(nums)
        ans = -1


        while(right>=left):

            mid = (left+right)//2

            if fun(mid):
                right = mid-1
                ans = mid

            else:
                left = mid+1

        return ans 

        