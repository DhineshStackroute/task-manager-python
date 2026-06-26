import json
import os

class FileHandler:

    @staticmethod
    def load_tasks(filename):
        if not os.path.exists(filename):
            return []

        with open(filename, "r") as file:
            return json.load(file)

    @staticmethod
    def save_tasks(filename, tasks):
        with open(filename, "w") as file:
            json.dump(tasks, file, indent=4)