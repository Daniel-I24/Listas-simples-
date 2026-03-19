from data_structures.linked_list import LinkedList
from models.task_node import TaskNode


class TaskService:
    def __init__(self):
        self._linked_list = LinkedList()

    def add_task(self, title: str) -> None:
        self._linked_list.append(title)

    def delete_task(self, title: str) -> bool:
        return self._linked_list.remove(title)

    def complete_task(self, title: str) -> bool:
        node: TaskNode | None = self._linked_list.find(title)
        if node is not None:
            node.completed = True
            return True
        return False

    def list_tasks(self) -> list[TaskNode]:
        return self._linked_list.get_all()