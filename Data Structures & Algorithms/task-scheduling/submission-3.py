class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:

        if n==0:
            return len(tasks)

        my_map = defaultdict(int)

        for i in tasks:
            my_map[i] +=1

        print(my_map)

        maxi, freq = -1,0
        for i in list(my_map.values()):

            if i == maxi:
                freq +=1

            if i>maxi:
                maxi = i
                freq = 1

        print(maxi-1,"*",n, "+", maxi, "+", freq-1)
        ans = ((maxi-1)*n) + maxi + (freq-1)
        if ans < len(tasks):
            return len(tasks)

        return ans
        