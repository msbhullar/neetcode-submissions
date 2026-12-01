class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        my_map = defaultdict(int)
        for i in nums:
            my_map[i] +=1


        bucket = [[] for _ in range(len(nums) + 1)]
        for key, val in my_map.items():
            bucket[val].append(key)
        
        ans = []
        for i in range(len(nums), 0,-1):
            for j in bucket[i]:
                ans.append(j)
                if len(ans)>= k:
                    return ans 

        return ans 
