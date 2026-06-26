from ui.task_ui import TaskUI

class Application:

    @staticmethod
    def run():

        ui = TaskUI()

        while True:

            print("""
======== TASK MANAGER ========

1. Add Task
2. View Tasks
3. Complete Task
4. Delete Task
5. Exit

==============================
""")

            choice = input("Enter Choice: ")

            match choice:

                case "1":
                    ui.add_task()

                case "2":
                    ui.view_tasks()

                case "3":
                    ui.complete_task()

                case "4":
                    ui.delete_task()

                case "5":
                    print("Thank You")
                    break

                case _:
                    print("Invalid Choice")

if __name__ == "__main__":
    Application.run()