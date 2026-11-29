class MinStack:

    def __init__(self):
        self.stack = []
        self.minstack = []

    def push(self, val: int) -> None:
        # add value to main stack as normal
        self.stack.append(val)
        if len(self.minstack) == 0:
            new_min = val # minstack empty so nothing to compare so val is min by default
        else:
            # minstack[-1] or top of min stack is smallest value before push
            new_min = min(val, self.minstack[-1]) # new min is prev min & val smallest num
        self.minstack.append(new_min)

    def pop(self) -> None:
        self.stack.pop()
        self.minstack.pop()

    def top(self) -> int:
        return self.stack[-1] #-1 means last element / top for stack

    def getMin(self) -> int:
        return self.minstack[-1]
