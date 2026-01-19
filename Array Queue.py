class Queue:
    def __init__(self, size):
        self.size = size
        self.queue = [None] * size
        self.front = 0
        self.rear = 0
        self.count = 0

    # Resize array when full
    def resize(self):
        print(f"⚠ Queue full. Resizing from {self.size} to {self.size * 2}")
        new_size = self.size * 2
        new_queue = [None] * new_size

        for i in range(self.count):
            new_queue[i] = self.queue[(self.front + i) % self.size]

        self.queue = new_queue
        self.front = 0
        self.rear = self.count
        self.size = new_size

    # Enqueue operation
    def enqueue(self, value):
        if self.count == self.size:
            self.resize()

        self.queue[self.rear] = value
        self.rear = (self.rear + 1) % self.size
        self.count += 1
        print(f"Enqueued: {value}")

    # Dequeue operation
    def dequeue(self):
        if self.count == 0:
            print("Queue is empty")
            return

        removed = self.queue[self.front]
        self.front = (self.front + 1) % self.size
        self.count -= 1
        print(f"Dequeued: {removed}")

    # Peek operation
    def peek(self):
        if self.count == 0:
            print("Queue is empty")
            return
        print("Front element:", self.queue[self.front])

    # Display queue
    def display(self):
        if self.count == 0:
            print("Queue is empty")
            return

        print("Queue elements:", end=" ")
        for i in range(self.count):
            print(self.queue[(self.front + i) % self.size], end=" ")
        print()

    # Find minimum and maximum
    def find_min_max(self):
        if self.count == 0:
            print("Queue is empty")
            return

        min_val = max_val = self.queue[self.front]
        for i in range(self.count):
            val = self.queue[(self.front + i) % self.size]
            if val < min_val:
                min_val = val
            if val > max_val:
                max_val = val

        print("Minimum element:", min_val)
        print("Maximum element:", max_val)


def main():
    # Initial size = 3
    q = Queue(3)

    # Insert elements
    q.enqueue(10)
    q.enqueue(20)
    q.enqueue(30)

    # This will trigger resizing
    q.enqueue(40)

    # Display queue
    q.display()

    # Peek
    q.peek()

    # Min and Max
    q.find_min_max()

    # Dequeue example
    q.dequeue()
    q.display()


if __name__ == "__main__":
    main()
