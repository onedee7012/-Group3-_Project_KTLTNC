class StackNode:
    def __init__(self, data):
        self.data = data
        self.next = None
        
class Stack:
    def __init__(self):
        self.top = None

    def is_empty(self):
        return self.top is None

    def push(self, value):
        new_node = StackNode(value)
        new_node.next = self.top
        self.top = new_node

    def pop(self):
        if self.is_empty():
            raise Exception("Stack rỗng")
        value = self.top.data
        self.top = self.top.next
        return value

    def peek(self):
        if self.is_empty():
            return None
        return self.top.data