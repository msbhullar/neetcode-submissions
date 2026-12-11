class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:

        q = deque() 
        ans =[]
        q.append(nums[0])

        i = 1
        while i<k:
            while q and q[-1] < nums[i]:
                q.pop()
            q.append(nums[i])
            i +=1

        ans.append(q[0])
        while i<len(nums):

            if q[0] == nums[i - k]:
                q.popleft()
                
            while q and q[-1] < nums[i]:
                q.pop()

            q.append(nums[i])
            ans.append(q[0])
            i+=1

        return ans 

            





        


        