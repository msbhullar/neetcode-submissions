class Solution:
    def minWindow(self, s: str, t: str) -> str:

        map_t = defaultdict(int)
        ans_l = float("inf")
        ans = ""
        for i in t:
            map_t[i]+=1

        have, need = 0, len(map_t)

        map_s = defaultdict(int)
        i,j = 0,0                    

        while(j<len(s)):
            map_s[s[j]] +=1

            if s[j] in map_t and map_t[s[j]] == map_s[s[j]]:
                have +=1

            while have == need:
                if j-i+1 < ans_l:
                    ans_l = j-i+1
                    ans = s[i:j+1]


                map_s[s[i]] -=1
                if s[i] in map_t and map_s[s[i]] < map_t[s[i]]:
                    have -=1
                i +=1

            j +=1

        return ans



        