class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        if len(s) != len(t):
            return False
        my_map = defaultdict(int)

        for i in s:
            my_map[i] +=1

        for i in t:
            my_map[i] -=1
            
            if my_map[i] < 0:
                return False

        return True
    