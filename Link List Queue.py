class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class QueueLinkedList:
    def __init__(self):
        self.front = None
        self.rear = None

    # Enqueue operation
    def enqueue(self, value):
        new_node = Node(value)
        if self.rear is None:
            self.front = self.rear = new_node
        else:
            self.rear.next = new_node
            self.rear = new_node
        print(f"Enqueued: {value}")

    # Dequeue operation
    def dequeue(self):
        if self.front is None:
            print("Queue is empty")
            return
        removed = self.front.data
        self.front = self.front.next
        if self.front is None:
            self.rear = None
        print(f"Dequeued: {removed}")

    # Peek operation
    def peek(self):
        if self.front is None:
            print("Queue is empty")
            return
        print("Front element:", self.front.data)

    # Find minimum and maximum
    def find_min_max(self):
        if self.front is None:
            print("Queue is empty")
            return

        min_val = max_val = self.front.data
        temp = self.front
        while temp:
            if temp.data < min_val:
                min_val = temp.data
            if temp.data > max_val:
                max_val = temp.data
            temp = temp.next

        print("Minimum value:", min_val)
        print("Maximum value:", max_val)

    # Display queue
    def display(self):
        if self.front is None:
            print("Queue is empty")
            return

        print("Queue elements:", end=" ")
        temp = self.front
        while temp:
            print(temp.data, end=" ")
            temp = temp.next
        print()


def main():
    q = QueueLinkedList()

    q.enqueue(10)
    q.enqueue(20)
    q.enqueue(30)
    q.enqueue(40)

    q.display()
    q.peek()

    q.find_min_max()

    q.dequeue()
    q.display()


if __name__ == "__main__":
    main()
