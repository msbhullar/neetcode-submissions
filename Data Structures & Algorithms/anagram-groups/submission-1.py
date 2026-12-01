class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        my_map = defaultdict(list)

        for st in strs:
            tp = [0]*26
            for i in st:
                tp[ord(i)-ord('a') ] += 1

            my_map[tuple(tp)].append(st)

        return list(my_map.values())

        