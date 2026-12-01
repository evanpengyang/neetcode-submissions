class MinStack:

    def __init__(self):
        self.stack = []
        self.minsofar = []
        self.started = False

    def push(self, val: int) -> None:
        self.stack.append(val)
        
        if not self.minsofar or self.minsofar[-1] >= val:
            self.minsofar.append(val)

    def pop(self) -> None:
        val = self.stack[-1]
        self.stack.pop()
        if len(self.minsofar) >= 1 and self.minsofar[-1] == val:
            self.minsofar.pop()

        return val

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        if len(self.minsofar) >= 1:
            return self.minsofar[-1]
        else:
            return 0
