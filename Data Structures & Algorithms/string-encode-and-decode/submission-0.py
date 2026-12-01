class Solution:

    def encode(self, strs: List[str]) -> str:

        num = len(strs)
        big_str = str(num) + "," + "0,"
        for i in strs:
            big_str += (str(len(i)) + ",")

        curr_len = len(big_str)
        for i in strs:
            big_str += i

        big_str += "," + str(curr_len)
        #print(big_str)
        return big_str

    def decode(self, s: str) -> List[str]:

        temp_strs = s.split(',')
        #print(temp_strs)
        num = int(temp_strs[0])

        ans = []
        curr_str = ""
        curr_comma = 1
        start = int(temp_strs[-1])
        end = int(temp_strs[-1])
        for i in range(num):
            start += int(temp_strs[curr_comma])
            curr_comma +=1
            end += int(temp_strs[curr_comma])
            #print(start, " : ", end)
            ans.append(s[start:end])

            #print(ans)

        return ans 



            




