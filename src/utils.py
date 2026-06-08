import csv
from src.task import Task

def load_tasks(file):
    import pandas as pd
    df = pd.read_csv(file)

    df["priority"] = df["priority"].astype(int)
    df["duration"] = df["duration"].astype(int)
    df["deadline"] = df["deadline"].astype(int)
    df["profit"] = df["profit"].astype(int)

    return df.to_dict(orient="records")


def save_report(schedule, missed, profit, output_path):
    with open(output_path, 'w', newline='') as file:
        writer = csv.writer(file)

        writer.writerow(["EXECUTED TASKS"])
        writer.writerow(["Task", "Profit"])

        for t in schedule:
            writer.writerow([t.name, t.profit])

        writer.writerow([])
        writer.writerow(["MISSED TASKS"])

        for t in missed:
            writer.writerow([t.name])

        writer.writerow([])
        writer.writerow(["TOTAL PROFIT", profit])