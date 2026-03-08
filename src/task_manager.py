"""
Task Manager - Core business logic
Manages tasks with priorities, deadlines, and user assignments.
"""

from datetime import datetime, timedelta


class Task:
    def __init__(self, id, title, priority, assignee=None, deadline_days=7):
        self.id = id
        self.title = title
        self.priority = priority  # 1=low, 2=medium, 3=high
        self.assignee = assignee
        self.completed = False
        self.created_at = datetime.now()
        # BUG 1: deadline is stored as string, not datetime object
        # should be: self.deadline = datetime.now() + timedelta(days=deadline_days)
        self.deadline = str(datetime.now() + timedelta(days=deadline_days))
        self.subtasks = []

    def complete(self):
        self.completed = True

    def add_subtask(self, subtask_title):
        self.subtasks.append(subtask_title)

    def is_overdue(self):
        # BUG 2: comparing string to datetime always raises TypeError
        return datetime.now() > self.deadline

    def days_remaining(self):
        # BUG 3: same string vs datetime issue, will crash
        delta = self.deadline - datetime.now()
        return delta.days


class TaskManager:
    def __init__(self):
        self.tasks = {}
        self.next_id = 1

    def add_task(self, title, priority=2, assignee=None, deadline_days=7):
        task = Task(self.next_id, title, priority, assignee, deadline_days)
        self.tasks[self.next_id] = task
        self.next_id += 1
        return task

    def get_task(self, task_id):
        # BUG 4: no KeyError handling — crashes if task_id doesn't exist
        return self.tasks[task_id]

    def delete_task(self, task_id):
        del self.tasks[task_id]

    def get_all_tasks(self):
        return list(self.tasks.values())

    def get_by_priority(self, priority):
        return [t for t in self.tasks.values() if t.priority == priority]

    def get_overdue_tasks(self):
        # BUG 5: calls is_overdue() which will crash due to BUG 2
        return [t for t in self.tasks.values() if not t.completed and t.is_overdue()]

    def get_user_tasks(self, username):
        return [t for t in self.tasks.values() if t.assignee == username]

    def completion_rate(self):
        if not self.tasks:
            return 0
        completed = sum(1 for t in self.tasks.values() if t.completed)
        return (completed / len(self.tasks)) * 100

    def summary(self):
        total = len(self.tasks)
        done = sum(1 for t in self.tasks.values() if t.completed)
        overdue = len(self.get_overdue_tasks())
        high_priority = len(self.get_by_priority(3))
        return {
            "total": total,
            "completed": done,
            "pending": total - done,
            "overdue": overdue,
            "high_priority": high_priority,
            "completion_rate": f"{self.completion_rate():.1f}%"
        }
