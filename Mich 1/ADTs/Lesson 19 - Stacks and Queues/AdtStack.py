class AdtStack:
    
    def __init__(self,Max = 10):
        self.__Stack = [None for _ in range(Max)]
        self.__top = -1
        self.__max = Max
        
    def isEmpty(self):
        return self.__top == 0  
    
    def isFull(self):
        return not self.__Stack[0] == None     
        
    def push(self,item):
        if self.isFull():
            print("cannot add to a full stack")
        else:    
            self.__top += 1
            self.__Stack[self.__top] = item
        
    def pop(self):
        if self.isEmpty() == False:
            return self.__Stack.pop()
        else:
            print("Error")
            return None
        
    def peek(self):
        if self.isEmpty() == False:
            return self.__Stack[self.__top]
        else:
            print("error")
            return None
        
    
    
def main():
    stack = AdtStack()
    if stack.isEmpty() == True and stack.isFull() == False:
        print("pass")
    else:
        print("fail")
        
    stack.push("A")
    stack.push("B")
    if stack.peek() == "B":
        print("pass")
    else:
        print("fail")
        
    stack.push("C" for i in range(8))
    if stack.isFull() == True:
        print("pass")
    else:
        print("fail")
    stack.push("F")
    
    for _ in range(10):
        print(stack.pop())
        
    result = stack.pop()
    peek_result = stack.peek()
    if result == None and peek_result == None:
        print("pass")
    else:
        print("fail")
        
if __name__ == "__main__":
    main()
    
        
    
        
    
            