class Solution:
    def characterReplacement(self, s: str, k: int) -> int:

        my_map = defaultdict(int)
        ans =0
        left = 0

        for right in range(len(s)):

            my_map[s[right]]+= 1
            while( (right-left+1) - ( max(my_map.values())) )> k:
                my_map[s[left]] -=1
                left += 1

            ans = max(ans, right-left+1)

        return ans 



        