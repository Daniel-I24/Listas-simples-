from models.task_node import TaskNode


class LinkedList:
    def __init__(self):
        self.head: TaskNode | None = None
        self.size: int = 0

    def append(self, title: str) -> None:
        new_node = TaskNode(title)
        if self.head is None:
            self.head = new_node
        else:
            current = self.head
            while current.next is not None:
                current = current.next
            current.next = new_node
        self.size += 1

    def remove(self, title: str) -> bool:
        current = self.head
        previous: TaskNode | None = None

        while current is not None:
            if current.title == title:
                if previous is None:
                    self.head = current.next
                else:
                    previous.next = current.next
                self.size -= 1
                return True
            previous = current
            current = current.next

        return False

    def find(self, title: str) -> TaskNode | None:
        current = self.head
        while current is not None:
            if current.title == title:
                return current
            current = current.next
        return None

    def get_all(self) -> list[TaskNode]:
        nodes: list[TaskNode] = []
        current = self.head
        while current is not None:
            nodes.append(current)
            current = current.next
        return nodes