class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        d = {
            ')': '(',
            '}': '{',
            ']': '['
        }
        for char in s:

            #print(char)
            if char in d.values():
                stack.append(char)
                #print("Added")

            else:
                if stack and stack[-1] == d[char]:
                    stack.pop()
                    #print("Pooped")

                else:
                    #print("False")
                    return False


        #print("OUT")
        if stack:
            return False

        return True

                
            

        