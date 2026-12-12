class MinStack:

    def __init__(self):
        self.stack = []
        self.minval = []

    def push(self, val: int) -> None:      
        if self.stack:
            if self.minval[-1]>=val:
                self.minval.append(val)
                self.stack.append(val)
            else:
                self.stack.append(val)
        else:
            self.minval.append(val)
            self.stack.append(val)

    def pop(self) -> None:
        minvalue = self.stack.pop()
        if self.minval[-1] == minvalue:
            self.minval.pop()        

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.minval[-1]
