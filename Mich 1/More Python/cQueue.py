
class CircularQueue:
    def __init__(self, max_capacity):
        self.__Q = [None] * max_capacity
        self.__capacity = max_capacity  # Tracks remaining free slots
        self.__front = 0
        self.__tail = 0

    def isFull(self):
        return self.__capacity == 0

    def isEmpty(self):
        return self.__capacity == len(self.__Q)

    def enqueue(self, item):
        if self.isFull():
            print("Cannot enqueue: queue is full.")
        
        self.__Q[self.__tail] = item
        self.__tail = (self.__tail + 1) % len(self.__Q)
        self.__capacity -= 1

    def dequeue(self):
        if self.isEmpty():
            print ("Cannot dequeue: queue is empty.")
        
        item = self.__Q[self.__front]
        self.__Q[self.__front] = None  # Clear reference
        self.__front = (self.__front + 1) % len(self.__Q)
        self.__capacity += 1
        return item

    def peek(self):
        if self.isEmpty():
            print("Cannot peek: queue is empty.")
        
        return self.__Q[self.__front]

def main():
    q = CircularQueue(2)

    # Testing full queue exception

    q.enqueue("A")
    q.enqueue("B")
    q.enqueue("C")  # Error
    
    for _ in range(10):
        print(f" peek()    : {q.peek()}")
        print(f" dequeue() : {q.dequeue()}")

main()