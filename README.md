# TaskFlow — Demo Project for DevPilot

A small Python task management CLI app. Built intentionally with **real bugs** to demonstrate DevPilot's debugging and documentation features.

## Structure

```
taskflow/
├── main.py              # Entry point
├── src/
│   ├── task_manager.py  # Core task logic
│   ├── auth.py          # Auth & sessions
│   └── stats.py         # Analytics & reports
└── tests/
    └── test_bugs.py     # Tests that expose the bugs
```

## Run it

```bash
python main.py
```

It will **crash** on the overdue check — that's intentional. Use DevPilot to find out why!

## Known Bugs (for DevPilot demo)

| # | File | Bug | Error Type |
|---|------|-----|-----------|
| 1 | task_manager.py | `deadline` stored as `str` instead of `datetime` | TypeError |
| 2 | task_manager.py | `is_overdue()` compares `datetime > str` → crash | TypeError |
| 3 | task_manager.py | `days_remaining()` subtracts `str - datetime` → crash | TypeError |
| 4 | task_manager.py | `get_task()` has no KeyError handling | KeyError |
| 5 | auth.py | `validate_password()` never returns `True` | Logic Bug |
| 6 | auth.py | MD5 used for password hashing | Security Bug |
| 7 | auth.py | Session timeout in minutes compared to seconds elapsed | Logic Bug |
| 8 | stats.py | `calculate_average([])` crashes on empty list | ZeroDivisionError |
| 9 | stats.py | `calculate_median()` wrong for even-length lists | Logic Bug |
| 10 | stats.py | `get_priority_distribution()` returns decimals not % | Logic Bug |

## Good DevPilot Demo Flow

1. **Index this repo** in DevPilot Code Chat
2. Ask: *"What bugs exist in this codebase?"*
3. Go to **Debugger → Analyze Error**, paste this stacktrace:
```
Traceback (most recent call last):
  File "main.py", line 44, in main
    overdue = manager.get_overdue_tasks()
  File "src/task_manager.py", line 52, in get_overdue_tasks
    return [t for t in self.tasks.values() if not t.completed and t.is_overdue()]
  File "src/task_manager.py", line 28, in is_overdue
    return datetime.now() > self.deadline
TypeError: '>' not supported between instances of 'datetime.datetime' and 'str'
```
4. Go to **Debugger → Custom Code**, paste `task_manager.py` content + error message
5. Go to **Documentation** → click any file to see auto-generated docs + flowchart
