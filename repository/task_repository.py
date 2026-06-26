from utils.file_handler import FileHandler

class TaskRepository:

    def __init__(self):
        self.file_name = "./data/tasks.json"

    def get_all_tasks(self):
        
        return FileHandler.load_tasks(self.file_name)

    def save_all_tasks(self, tasks):
        FileHandler.save_tasks(self.file_name, tasks)