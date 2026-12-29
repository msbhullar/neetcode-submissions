class Solution:
    def isHappy(self, n: int) -> bool:

        my_set = set()
        repeat = False

        def fun(curr_num):
            new_num = 0
            while(curr_num):
                temp = curr_num%10
                curr_num = curr_num//10
                new_num += temp*temp
            return new_num


        while(1):
            if n==1:
                return True
            if n in my_set:
                return False
            
            my_set.add(n)
            n = fun(n)

        






            

        