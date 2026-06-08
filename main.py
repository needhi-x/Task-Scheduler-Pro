from src.task import Task
from src.scheduler import TaskScheduler
from src.utils import save_report


def main():

    # Sample Tasks (you can also load CSV)
    tasks = [
        Task("A", 5, 10, 3, 100),
        Task("B", 3, 8, 2, 60),
        Task("C", 9, 12, 4, 200),
        Task("D", 1, 5, 1, 30),
        Task("E", 7, 15, 5, 150),
    ]

    scheduler = TaskScheduler(tasks)

    schedule, missed, profit = scheduler.schedule_tasks()

    print("\n===== OPTIMIZED SCHEDULE =====")
    for t in schedule:
        print(f"{t.name} | Profit: {t.profit}")

    print("\n===== MISSED TASKS =====")
    for t in missed:
        print(t.name)

    print("\nTOTAL PROFIT:", profit)

    save_report(schedule, missed, profit, "outputs/report.csv")


if __name__ == "__main__":
    main()