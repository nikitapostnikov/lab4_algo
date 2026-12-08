from .errors import StackSyntaxError


class Stack:
    def __init__(self):
        self.items=[]

    def add(self,item):
        self.items.append(item)

    def pop(self):
        if len(self.items)==0:
            raise StackSyntaxError("Trying to pop from empty stack")
        return self.items.pop()

    def next(self):
        if len(self.items)==0:
            raise StackSyntaxError("Trying to access next element from empty stack")
        return self.items[-1]

    def __len__(self):
        return len(self.items)

    def __bool__(self):
        return len(self.items)>0