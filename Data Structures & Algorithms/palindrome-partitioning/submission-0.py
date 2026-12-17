class Solution:
    def partition(self, s: str) -> List[List[str]]:
        
        ans = []
        curr = []

        def palindrom(i,j):
            while(i<j):
                if s[i]!=s[j]:
                    return False
                i+=1
                j-=1
            return True


        def fun(i,j):
            if i == len(s):
                ans.append(curr[:])
                return

            if j == len(s):
                return 
                
            if palindrom(i,j):
                curr.append(s[i:j+1])
                fun(j+1,j+1)
                curr.pop()

            fun(i,j+1) 

        fun(0,0)
        return ans



            

            






