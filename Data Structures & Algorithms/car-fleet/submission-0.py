class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:

        arr= []
        for i in range(len(position)):
            arr.append([target- position[i], (target-position[i])/speed[i]])

        arr.sort()

        curr_time = arr[0][1]
        ans = 1

        for dis, time  in arr[1:]:
            if time > curr_time:
                curr_time = time
                ans +=1

        return ans

        
        