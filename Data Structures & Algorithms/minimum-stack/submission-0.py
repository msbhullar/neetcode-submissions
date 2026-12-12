class MinStack:

    def __init__(self):
        self.st = []
        self.st_min = []
        

    def push(self, val: int) -> None:
        self.st.append(val)

        if not self.st_min:
            self.st_min.append(val)

        elif val <= self.st_min[-1]:
            self.st_min.append(val)

        

    def pop(self) -> None:
        poped = self.st.pop()
        if self.st_min and poped == self.st_min[-1]:
            self.st_min.pop()

        

    def top(self) -> int:

        if self.st:
            return self.st[-1]
 

    def getMin(self) -> int:
        if self.st_min:
            return self.st_min[-1]
        
