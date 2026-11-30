class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        my_map1 = defaultdict(int)
        my_map2 = defaultdict(int)

        for i in s:
            my_map1[i] +=1

        for i in t:
            my_map2[i] +=1

        if my_map1 == my_map2:
            return True

        return False
        