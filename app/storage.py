from typing import List, Optional
from app.models import Task

class TaskStore:
    def __init__(self):
        self.tasks: List[Task] = []
        self.next_id = 1

    def add_task(self, task: Task) -> Task:
        task.id = self.next_id
        self.next_id += 1
        self.tasks.append(task)
        return task

    def get_all_tasks(self) -> List[Task]:
        return self.tasks

    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None