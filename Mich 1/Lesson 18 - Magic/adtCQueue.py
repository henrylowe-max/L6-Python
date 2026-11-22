class AdtCQueue:

    def __init__(self, max_size):
        self.max_size = max_size
        self.queue = [None] * max_size
        self.front = -1
        self.rear = -1

    def isEmpty(self):
        return self.front == -1

    def isFull(self):
        return (self.rear + 1) % self.max_size == self.front

    def enQueue(self, item):
        if self.isFull():
            raise OverflowError("Queue is full")

        if self.isEmpty():
            self.front = 0

        self.rear = (self.rear + 1) % self.max_size
        self.queue[self.rear] = item

    def deQueue(self):
        if self.isEmpty():
            raise IndexError("Queue is empty")

        item = self.queue[self.front]
        self.queue[self.front] = None

        if self.front == self.rear:
            self.front = -1
            self.rear = -1
        else:
            self.front = (self.front + 1) % self.max_size

        return item

    def peek(self):
        if self.isEmpty():
            raise IndexError("Queue is empty")
        return self.queue[self.front]

    def __str__(self):
        if self.isEmpty():
            return "AdtCQueue([])"

        elements = []
        i = self.front
        while True:
            elements.append(str(self.queue[i]))
            if i == self.rear:
                break
            i = (i + 1) % self.max_size
        return f"AdtCQueue([{', '.join(elements)}])"

    def __repr__(self):
        return (
            f"AdtCQueue(max_size={self.max_size}, front={self.front},"
            f" rear={self.rear}, raw={self.queue!r})"
        )


class Node:

    def __init__(self, data, priority):
        self.data = data
        self.priority = priority

    def __gt__(self, other):
        return self.priority > other.priority

    def __eq__(self, other):
        if not isinstance(other, Node):
            return False
        return self.priority == other.priority

    def __lt__(self, other):
        return self.priority < other.priority

    def __str__(self):
        return f"({self.data}, p={self.priority})"

    def __repr__(self):
        return f"Node(data={self.data!r}, priority={self.priority!r})"


class AdtPCQueue(AdtCQueue):

    def enQueue(self, node):
        if not isinstance(node, Node):
            raise TypeError("AdtPCQueue only accepts Node objects")
        if self.isFull():
            raise OverflowError("Priority Queue is full")

        if self.isEmpty():
            self.front = 0
            self.rear = 0
            self.queue[0] = node
            return

        curr = self.rear
        self.rear = (self.rear + 1) % self.max_size

        while True:
            if self.queue[curr] < node:
                next_pos = (curr + 1) % self.max_size
                self.queue[next_pos] = self.queue[curr]

                if curr == self.front:
                    self.queue[curr] = node
                    break
                curr = (curr - 1 + self.max_size) % self.max_size
            else:
                insert_pos = (curr + 1) % self.max_size
                self.queue[insert_pos] = node
                break


def main():
    print("--- Testing AdtCQueue ---")
    cq = AdtCQueue(3)
    print("Is empty? (Expected True):", cq.isEmpty())

    cq.enQueue("A")
    cq.enQueue("B")
    cq.enQueue("C")
    print("Queue after A, B, C:", cq)
    print("Is full? (Expected True):", cq.isFull())
    print("Peek front (Expected A):", cq.peek())

    print("Dequeued:", cq.deQueue())
    cq.enQueue("D")  # Tests circular wrap-around
    print("Queue after dequeue & enqueue D:", cq)
    print("Repr output:", repr(cq))

    print("\n--- Testing Node Magic Methods ---")
    n1 = Node("Low Task", 1)
    n2 = Node("High Task", 10)
    n3 = Node("Another High Task", 10)
    print(f"{n2} > {n1} (Expected True):", n2 > n1)
    print(f"{n1} < {n2} (Expected True):", n1 < n2)
    print(f"{n2} == {n3} (Expected True):", n2 == n3)

    print("\n--- Testing AdtPCQueue ---")
    pq = AdtPCQueue(4)
    pq.enQueue(Node("Low", 1))
    pq.enQueue(Node("High", 10))
    pq.enQueue(Node("Medium", 5))
    pq.enQueue(Node("Urgent", 20))

    print("Priority Queue state:", pq)
    print("Dequeue 1st (Expected Urgent):", pq.deQueue())
    print("Dequeue 2nd (Expected High):", pq.deQueue())
    print("Dequeue 3rd (Expected Medium):", pq.deQueue())
    print("Dequeue 4th (Expected Low):", pq.deQueue())
    print("Is empty now? (Expected True):", pq.isEmpty())


if __name__ == "__main__":
    main()