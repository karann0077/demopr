"""
Tests that expose all the bugs in the demo project.
Run with: python -m pytest tests/test_bugs.py -v
"""
import sys
sys.path.insert(0, '..')

import pytest
from src.task_manager import TaskManager, Task
from src.auth import UserStore, SessionManager, validate_password
from src.stats import calculate_average, calculate_median, get_priority_distribution


# ── task_manager.py bugs ───────────────────────────────────────────────────────

def test_bug1_deadline_is_string():
    """BUG 1: deadline should be datetime but is stored as str"""
    t = Task(1, "test", 2)
    assert isinstance(t.deadline, str), "deadline is a string — should be datetime"


def test_bug2_is_overdue_crashes():
    """BUG 2: is_overdue() crashes with TypeError: datetime > str"""
    t = Task(1, "test", 2, deadline_days=-1)
    with pytest.raises(TypeError):
        t.is_overdue()  # crashes here


def test_bug3_days_remaining_crashes():
    """BUG 3: days_remaining() crashes because str - datetime is invalid"""
    t = Task(1, "test", 2)
    with pytest.raises(TypeError):
        t.days_remaining()


def test_bug4_get_task_keyerror():
    """BUG 4: get_task raises KeyError for missing IDs"""
    m = TaskManager()
    with pytest.raises(KeyError):
        m.get_task(999)


# ── auth.py bugs ───────────────────────────────────────────────────────────────

def test_bug5_validate_password_never_returns_true():
    """BUG 5: validate_password always returns False even for valid passwords"""
    valid, msg = validate_password("secure123")
    # This FAILS — it returns False even though password is valid
    assert valid is True, f"Valid password rejected: {msg}"


def test_bug6_session_timeout_too_short():
    """BUG 7: 30-minute timeout actually expires in 30 SECONDS"""
    import time
    sm = SessionManager(timeout_minutes=30)
    token = sm.create_session("alice")

    # Wait 31 seconds — session should still be valid (it's 30 MINUTES)
    # But it expires because timeout=30 is compared to elapsed seconds
    time.sleep(31)
    valid, user = sm.validate_session(token)
    assert valid is True, "Session expired after 31s — timeout bug!"


def test_bug7_register_always_fails():
    """BUG 5 cascades: register always fails because validate_password always returns False"""
    store = UserStore()
    ok, msg = store.register("alice", "validpass1")
    assert ok is True, f"Registration failed for valid password: {msg}"


# ── stats.py bugs ──────────────────────────────────────────────────────────────

def test_bug8_average_empty_list():
    """BUG 8: calculate_average crashes on empty list"""
    with pytest.raises(ZeroDivisionError):
        calculate_average([])


def test_bug9_median_even_list():
    """BUG 9: median of even list should be average of two middle values"""
    result = calculate_median([1, 2, 3, 4])
    assert result == 2.5, f"Expected 2.5 but got {result} — median bug!"


def test_bug10_priority_distribution_returns_decimals():
    """BUG 10: returns decimals (0.5) instead of percentages (50.0)"""
    m = TaskManager()
    m.add_task("a", priority=1)
    m.add_task("b", priority=2)
    tasks = m.get_all_tasks()
    dist = get_priority_distribution(tasks)
    for val in dist.values():
        assert val > 1, f"Expected percentage like 50.0 but got {val} — not multiplied by 100"
