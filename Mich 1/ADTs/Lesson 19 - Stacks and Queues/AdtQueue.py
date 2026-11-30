class AdtQueue:
    
    def __init__(self):
        self.__Queue = []
        
    def isEmpty(self):
        return len(self.__Queue) == 0          
        
    def enQueue(self,item):
       self.__Queue.append(item)
        
    def deQueue(self):
        if self.isEmpty() == False:
            return self.__Queue.pop(0)
        else:
            print("Error")
            return None
        
    def peek(self):
        if self.isEmpty() == False:
            return self.__Queue[0]
        else:
            print("error")
            return None
        
    
    
def main():
    Q1 = AdtQueue()
    print(f"Q1 : {Q1}")
    for x in range(1,11):
        Q1.enQueue(x)
        print(f"Q1 = {Q1}")
    
    
    
        
        
    
        