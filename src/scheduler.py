import heapq
import pandas as pd
from itertools import count

class TaskScheduler:
    def __init__(self, tasks):
        self.tasks = self._clean_tasks(tasks)
        self.counter = count()   # to avoid dict comparison issue

    # ✅ FIX 1: Ensure all rows are proper dictionaries
    def _clean_tasks(self, tasks):
        clean = []

        # If coming from CSV (DataFrame)
        if isinstance(tasks, pd.DataFrame):
            tasks = tasks.to_dict(orient="records")

        for t in tasks:
            # Skip invalid rows
            if not isinstance(t, dict):
                continue

            try:
                clean.append({
                    "task_id": str(t.get("task_id", "")),
                    "deadline": int(t.get("deadline", 0)),
                    "duration": int(t.get("duration", 1)),
                    "priority": int(t.get("priority", 1))
                })
            except:
                continue

        return clean

    # ✅ PREMIUM SCHEDULER (Priority + Deadline)
    def run_premium(self):
        heap = []
        time = 0
        schedule = []
        missed = []
        total_profit = 0

        # Sort by deadline first
        tasks_sorted = sorted(self.tasks, key=lambda x: x["deadline"])

        i = 0
        n = len(tasks_sorted)

        while i < n or heap:

            # Add tasks whose deadline >= current time
            while i < n and tasks_sorted[i]["deadline"] >= time:
                t = tasks_sorted[i]

                # ✅ FIX 2: Heap push with tie-breaker (no dict compare)
                heapq.heappush(
                    heap,
                    (-t["priority"], next(self.counter), t)
                )
                i += 1

            if heap:
                _, _, task = heapq.heappop(heap)

                # Execute task
                start = time
                end = time + task["duration"]

                schedule.append({
                    "task_id": task["task_id"],
                    "start": start,
                    "end": end,
                    "status": "Done"
                })

                total_profit += task["priority"]
                time = end

            else:
                time += 1

        # Remaining tasks → missed
        remaining_ids = {t["task_id"] for t in self.tasks}
        done_ids = {t["task_id"] for t in schedule}

        for tid in remaining_ids - done_ids:
            missed.append(tid)

        timeline_df = pd.DataFrame(schedule)

        return schedule, missed, total_profit, timeline_df