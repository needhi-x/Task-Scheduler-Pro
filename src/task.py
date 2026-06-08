class Task:
    def __init__(self, task_id, name, priority, deadline, duration, profit, status="pending"):
        self.task_id = task_id
        self.name = name
        self.priority = priority
        self.deadline = deadline
        self.duration = duration
        self.profit = profit
        self.status = status

    def score(self):
        return self.priority * 2 + self.profit

    def __lt__(self, other):
        return self.score() > other.score()