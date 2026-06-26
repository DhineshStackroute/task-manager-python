from services.task_service import TaskService

class TaskUI:

    def __init__(self):
        self.service = TaskService()

    def add_task(self):

        title = input("Task Title: ")
        description = input("Description: ")
        priority = input("Priority (High/Medium/Low): ")
        due_date = input("Due Date (DD-MM-YYYY): ")

        self.service.add_task(
            title,
            description,
            priority,
            due_date
        )

        print("Task Added Successfully")

    def view_tasks(self):

        tasks = self.service.get_tasks()

        if not tasks:
            print("No Tasks Found")
            return

        print("\n==============================")

        for task in tasks:

            print(f"""
ID          : {task['task_id']}
Title       : {task['title']}
Description : {task['description']}
Priority    : {task['priority']}
Due Date    : {task['due_date']}
Status      : {task['status']}
==============================
""")

    def complete_task(self):

        task_id = int(
            input("Enter Task ID to Complete: ")
        )

        self.service.complete_task(task_id)

        print("Task Completed Successfully")

    def delete_task(self):

        task_id = int(
            input("Enter Task ID to Delete: ")
        )

        self.service.delete_task(task_id)

        print("Task Deleted Successfully")