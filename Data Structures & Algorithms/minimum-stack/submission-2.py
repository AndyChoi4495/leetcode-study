class MinStack:

    def __init__(self):
        self.stack = []
        self.trackMin = []

        # 
    def push(self, val: int) -> None:
        self.stack.append(val)
        
        if self.trackMin:
            val = min(self.trackMin[-1], val)
     
        self.trackMin.append(val)

    def pop(self) -> None:
        self.stack.pop()
        self.trackMin.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.trackMin[-1]
