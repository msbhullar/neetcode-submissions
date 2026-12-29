class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:

        ans = []

        carry = 1
        for i in reversed(digits):
            new_num = i + carry
            carry = new_num//10
            new_num = new_num%10
            ans.append(new_num)
        
        if carry:
            ans.append(carry)

        print(ans)
        return ans[::-1]


        