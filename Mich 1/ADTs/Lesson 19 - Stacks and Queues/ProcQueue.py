def createQueue():
    queue = []
    return queue

def isEmpty(queue):
    return len(queue) == 0

def enQueue(queue, item):
    queue.append(item)
    
def deQueue(queue):
    if isEmpty(queue) == True:
        print("Cannot dequeue in an empty queue")
    else:
        return queue.pop(0)

def peek(queue):
    if isEmpty(queue) == True:
            print("Cannot peek in an empty queue")
    else:
        return queue[0]
    
def size(queue):
    return len(queue)
    
    
def main():
    Q = createQueue()
    enQueue(Q,"A")
    enQueue(Q,"B")
    enQueue(Q,"C")
    peek(Q)
    print(Q)
    for _ in range(3):
        print(deQueue(Q))    
    print(isEmpty(Q))
    deQueue(Q)
    peek(Q)
    
if __name__ == "__main__":
    main()
        
    
    