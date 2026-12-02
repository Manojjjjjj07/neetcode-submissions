class MinStack:

    def __init__(self):
        self.stack = []
        self.minval = None

    def push(self, val: int) -> None:
        self.stack.append(val)        
        self.minval = min(self.stack)

    def pop(self) -> None:
        self.stack.pop()
        if self.stack:
            self.minval = min(self.stack)
        else:
            self.minval = None

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.minval
