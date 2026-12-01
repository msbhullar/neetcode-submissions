class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        my_map = defaultdict(int)

        for i in nums:
            my_map[i] +=1

        arr = []
        for key, val in my_map.items():
            arr.append([val, key])
        arr.sort(key = lambda x: x[0], reverse=True)

        ans = []
        for i in range(k):
            ans.append(arr[i][1])

        return ans 



        