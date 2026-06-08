import matplotlib.pyplot as plt

def draw_gantt(schedule):
    if not schedule:
        print("No tasks to display.")
        return

    fig, ax = plt.subplots()

    for task in schedule:
        task_id = task.get("task_id", "Unknown")
        start = task.get("start", 0)
        end = task.get("end", 0)

        ax.barh(task_id, end - start, left=start)

    ax.set_xlabel("Time")
    ax.set_ylabel("Tasks")
    ax.set_title("📊 Task Scheduling Gantt Chart")

    ax.grid(True)

    plt.tight_layout()
    plt.show()