"""
main.py - Entry point for the Task Manager CLI app
Run this to see the app in action (and trigger the bugs!)
"""

from src.task_manager import TaskManager
from src.auth import UserStore, SessionManager
from src.stats import generate_report, get_completion_trend, productivity_score


def main():
    print("=== Task Manager Demo ===\n")

    # Setup
    users = UserStore()
    sessions = SessionManager(timeout_minutes=30)
    manager = TaskManager()

    # Register users
    ok, msg = users.register("alice", "secure123")
    print(f"Register alice: {msg}")

    ok, msg = users.register("bob", "password1")
    print(f"Register bob: {msg}")

    # Login
    ok, msg = users.login("alice", "secure123")
    print(f"Login alice: {msg}")

    if ok:
        token = sessions.create_session("alice")
        print(f"Session token: {token}")

    # Add tasks
    t1 = manager.add_task("Build landing page", priority=3, assignee="alice", deadline_days=3)
    t2 = manager.add_task("Write unit tests", priority=2, assignee="bob", deadline_days=5)
    t3 = manager.add_task("Fix login bug", priority=3, assignee="alice", deadline_days=1)
    t4 = manager.add_task("Update README", priority=1, assignee="bob", deadline_days=10)
    t5 = manager.add_task("Deploy to production", priority=3, assignee="alice", deadline_days=2)

    # Complete some tasks
    t1.complete()
    t4.complete()

    print(f"\nTasks added: {len(manager.get_all_tasks())}")
    print(f"Alice's tasks: {len(manager.get_user_tasks('alice'))}")

    # This will CRASH — triggers BUG 2 (string vs datetime comparison)
    print("\n--- Checking overdue tasks ---")
    overdue = manager.get_overdue_tasks()
    print(f"Overdue: {len(overdue)}")

    # Report
    print("\n" + generate_report(manager))

    # Trend
    print("\n--- Completion Trend ---")
    trend = get_completion_trend(manager.get_all_tasks())
    for day in trend:
        print(f"  {day['day']}: {day['completed']} completed")

    # Score
    score = productivity_score(manager.get_all_tasks())
    print(f"\nProductivity Score: {score:.1f}/100")


if __name__ == "__main__":
    main()
