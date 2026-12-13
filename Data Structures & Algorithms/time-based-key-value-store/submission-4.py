class TimeMap:

    def __init__(self):

        self.my_map = defaultdict(list)


    def set(self, key: str, value: str, timestamp: int) -> None:

        self.my_map[key].append([value, timestamp])
        

    def get(self, key: str, timestamp: int) -> str:
        
        my_st = self.my_map[key]
        if not my_st or timestamp < my_st[0][1]:
            return ""
        if timestamp >= my_st[-1][1]:
            return my_st[-1][0] 

        right = len(my_st)-1
        left = 0

        ans = 0

        while(right >= left):
            mid = (left+right)//2

            if my_st[mid][1] <= timestamp:
                left = mid+1
                ans = mid
            else:
                right = mid-1

        return my_st[ans][0] 



        
