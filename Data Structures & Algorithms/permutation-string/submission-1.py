class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:

        map_s1 = defaultdict(int)
        for i in s1:
            map_s1[i] +=1

        for i in range(len(s2)):

            if s2[i] in map_s1:
                temp_map = map_s1.copy()

                while( i < len(s2) and s2[i] in temp_map):
                    #print(s2[i])
                    #print(temp_map)
                    temp_map[s2[i]] -=1
                    if temp_map[s2[i]] == 0:
                        temp_map.pop(s2[i])

                    if not temp_map:
                        return True
                    i+=1

        return False


        