class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:


        def fun(k):
            curr_h = 0

            for i in piles:
                curr_h += ( -(-i//k) )

            if curr_h <= h: return True
            return False

        right = max(piles)
        left = 1
        ans = 0

        while right>=left:

            mid = (left +right) //2
            if fun(mid):
                right = mid-1
                ans = mid

            else:
                left = mid+1

        return ans




        