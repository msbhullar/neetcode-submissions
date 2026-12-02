class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:

        if len(s1) > len(s2):
            return False

        size1 = len(s1)
        map_s1 = defaultdict(int)
        for i in s1:
            map_s1[i] +=1

        
        map_s2 = defaultdict(int)
        for i in s2[:len(s1)]:
            map_s2[i] +=1

        if map_s1 == map_s2:
            return True

        left = 0
        right = len(s1)

        while(right<len(s2)):
            map_s2[s2[right]] +=1
            map_s2[s2[left]] -=1
            if map_s2[s2[left]] == 0:
                map_s2.pop(s2[left])

            if map_s1 == map_s2:
                return True

            right +=1
            left+=1

        return False

