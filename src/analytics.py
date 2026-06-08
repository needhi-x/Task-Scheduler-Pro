def generate_stats(tasks, schedule, missed, profit):
    return {
        "total_tasks": len(tasks),
        "completed": len(schedule),
        "missed": len(missed),
        "success_rate": round(len(schedule)/len(tasks)*100, 2),
        "total_profit": profit
    }