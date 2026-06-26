from models.task import Task
from repository.task_repository import TaskRepository

class TaskService:

    def __init__(self):
        self.repo = TaskRepository()

    def add_task(self, title, description,
                 priority, due_date):
        # tasks=[]
       
        tasks = self.repo.get_all_tasks()

        task_id = len(tasks) + 1

        task = Task(
            task_id,
            title,
            description,
            priority,
            due_date
        )

        tasks.append(task.to_dict())

        self.repo.save_all_tasks(tasks)

    def get_tasks(self):
        return self.repo.get_all_tasks()

    def complete_task(self, task_id):

        tasks = self.repo.get_all_tasks()

        for task in tasks:
            if task["task_id"] == task_id:
                task["status"] = "Completed"

        self.repo.save_all_tasks(tasks)

    def delete_task(self, task_id):

        tasks = self.repo.get_all_tasks()

        tasks = [
            task for task in tasks
            if task["task_id"] != task_id
        ]

        self.repo.save_all_tasks(tasks)