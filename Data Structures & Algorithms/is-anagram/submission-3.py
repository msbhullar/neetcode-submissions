class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        my_map = defaultdict(int)

        for i in s:
            my_map[i] +=1

        for i in t:
            if i not in my_map:
                return False
            
            my_map[i] -= 1
            if my_map[i] == 0:
                my_map.pop(i)

        
        if not my_map:
            return True

        return False
    