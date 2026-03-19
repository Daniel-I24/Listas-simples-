class TaskNode:
    def __init__(self, title: str):
        self.title: str = title
        self.completed: bool = False
        self.next: "TaskNode | None" = None