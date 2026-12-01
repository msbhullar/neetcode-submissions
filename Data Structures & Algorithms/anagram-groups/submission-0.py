class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        my_map = defaultdict(list)

        def convert(st):
            tp = [0 for _ in range(26)]
            for i in st:
                tp[ord(i)-ord('a') ] += 1
            return tp

        for st in strs:
            tp = tuple(convert(st))
            my_map[tp].append(st)

        return list(my_map.values())

        