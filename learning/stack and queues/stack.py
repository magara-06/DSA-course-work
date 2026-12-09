class Stack:
    def __init__(self):
        self.stack = []
        
    #adding an item to the stack
    def push(self,item):
        self.stack.append(item)
        
    #checking if the stack is empty
    def is_empty(self):
        return len(self.stack) == 0
    
    #removing the top element
    def pop(self):
        if self.is_empty():
            return "The stack is empty"
        
        return self.stack.pop()
    
    #viewing the top element in the stack
    def peek(self):
        if self.is_empty():
            return "The stack is empty"
        
        return self.stack[-1]
    
    #return the number of elements in the stack
    def size(self):
        return len(self.stack)


shop = Stack()

shop.push("mango")
shop.push("tomato")
shop.push("oranges")
shop.push("milk")

shop.pop()
print(shop.peek())