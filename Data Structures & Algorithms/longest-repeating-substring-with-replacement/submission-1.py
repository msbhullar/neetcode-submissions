class Solution:
    def characterReplacement(self, s: str, k: int) -> int:

        my_map = defaultdict(int)
        ans =0
        left = 0
        max_freq = 0

        for right in range(len(s)):

            my_map[s[right]]+= 1
            max_freq = max(max_freq, my_map[s[right]])

            while (right-left+1) - max_freq> k:
                my_map[s[left]] -=1
                left += 1

            ans = max(ans, right-left+1)

        return ans 



        