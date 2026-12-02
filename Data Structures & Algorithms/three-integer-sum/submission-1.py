class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:

        nums.sort()
        ans =[]
        i=0
        while i < (len(nums)):

            start = i+1
            end = len(nums)-1

            while(start<end):

                if nums[i] + nums[start] + nums[end] == 0:
                    ans.append([nums[i], nums[start], nums[end]])

                    start +=1
                    while(start<end and nums[start] == nums[start-1]):
                        start +=1

                    end -=1
                    while(start<end and nums[end] == nums[end+1]):
                        end -=1

                elif nums[i] + nums[start] + nums[end] < 0:
                    start +=1
                    while(start<end and nums[start] == nums[start-1]):
                        start +=1

                else:
                    end -=1
                    while(start<end and nums[end] == nums[end+1]):
                        end -=1
            i +=1 
            while i < len(nums) and nums[i] == nums[i-1]:
                i +=1

        return ans 



        