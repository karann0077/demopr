"""
Stats - Analytics and reporting for the task manager
Calculates productivity metrics, trends, and generates reports.
"""


def calculate_average(numbers):
    # BUG 11: No ZeroDivisionError guard — crashes on empty list
    return sum(numbers) / len(numbers)


def calculate_median(numbers):
    if not numbers:
        return None
    sorted_nums = sorted(numbers)
    mid = len(sorted_nums) // 2
    # BUG 12: Even-length lists return single middle element instead of average of two middle values
    return sorted_nums[mid]


def get_priority_distribution(tasks):
    """Returns percentage of tasks at each priority level."""
    if not tasks:
        return {}
    total = len(tasks)
    dist = {}
    for task in tasks:
        p = task.priority
        dist[p] = dist.get(p, 0) + 1
    # BUG 13: divides count by total but doesn't multiply by 100 — returns decimals not %
    return {k: v / total for k, v in dist.items()}


def get_completion_trend(tasks, days=7):
    """Returns list of daily completion counts for the last N days."""
    from datetime import datetime, timedelta
    trend = []
    now = datetime.now()
    for i in range(days):
        day = now - timedelta(days=i)
        # BUG 14: compares datetime to string created_at (same root bug as task_manager.py)
        count = sum(
            1 for t in tasks
            if t.completed and t.created_at.date() == day.date()
        )
        trend.append({"day": day.strftime("%a"), "completed": count})
    # BUG 15: returns in reverse order (oldest first would be better for charts)
    return trend


def productivity_score(tasks):
    """Score from 0-100 based on completion rate and priority weighting."""
    if not tasks:
        return 0
    weights = {1: 1, 2: 2, 3: 3}
    total_weight = sum(weights.get(t.priority, 1) for t in tasks)
    completed_weight = sum(weights.get(t.priority, 1) for t in tasks if t.completed)
    # BUG 16: if all tasks are low priority, total_weight could equal 0 — ZeroDivision
    return (completed_weight / total_weight) * 100


def generate_report(manager):
    """Generates a full text report of the task manager state."""
    tasks = manager.get_all_tasks()
    summary = manager.summary()

    lines = [
        "=" * 40,
        "     TASK MANAGER REPORT",
        "=" * 40,
        f"Total Tasks   : {summary['total']}",
        f"Completed     : {summary['completed']}",
        f"Pending       : {summary['pending']}",
        f"Overdue       : {summary['overdue']}",
        f"High Priority : {summary['high_priority']}",
        f"Completion    : {summary['completion_rate']}",
        "-" * 40,
    ]

    priorities = get_priority_distribution(tasks)
    for level, pct in priorities.items():
        label = {1: "Low", 2: "Medium", 3: "High"}.get(level, "Unknown")
        lines.append(f"  {label}: {pct:.1f}%")

    return "\n".join(lines)
