class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        

        my_map = defaultdict(list)
        for i in range(len(s)):
            my_map[s[i]].append(i)


        ans = []
        i=0
        while( i<len(s) ):

            start = i
            end = my_map[s[start]][-1]
            while (i < end):
                end = max(end, my_map[s[i]][-1])
                i+=1

            ans.append(end-start+1)
            i+=1

        return ans 