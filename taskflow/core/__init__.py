"""
Core module - Business logic for task management and scheduling.
"""

from .task_manager import (
    load_tasks,
    save_tasks,
    add_task,
    toggle_task,
    mark_done,
    delete_task,
    get_task,
    get_completed_tasks,
    get_pending_tasks,
)
from .scheduler import generate_schedule

__all__ = [
    "load_tasks",
    "save_tasks",
    "add_task",
    "toggle_task",
    "mark_done",
    "delete_task",
    "get_task",
    "get_completed_tasks",
    "get_pending_tasks",
    "generate_schedule",
]
