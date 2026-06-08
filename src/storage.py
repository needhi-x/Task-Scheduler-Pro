import csv
from src.task import Task

def load_tasks(file_path):
    tasks = []
    with open(file_path, "r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            tasks.append(Task(
                int(row["task_id"]),
                row["name"],
                int(row["priority"]),
                int(row["deadline"]),
                int(row["duration"]),
                int(row["profit"]),
                row["status"]
            ))
    return tasks


def save_report(schedule, missed, profit, path="outputs/report.csv"):
    with open(path, "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow(["TASK", "START", "END", "PROFIT"])

        for task, start, end in schedule:
            writer.writerow([task.name, start, end, task.profit])

        writer.writerow([])
        writer.writerow(["MISSED TASKS"])
        for t in missed:
            writer.writerow([t.name])

        writer.writerow([])
        writer.writerow(["TOTAL PROFIT", profit])