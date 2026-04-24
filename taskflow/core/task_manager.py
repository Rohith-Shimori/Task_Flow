"""
task_manager.py
Handles the persistence and state management of tasks using a JSON backend.
Provides professional-grade task manipulation logic with strict typing.
"""
import json
import os
from datetime import datetime
from typing import List, Dict, Any, Optional

# Ensure the data directory exists
os.makedirs("data", exist_ok=True)
FILE_PATH = "data/tasks.json"

def load_tasks() -> List[Dict[str, Any]]:
    """
    Loads tasks from the local JSON storage.
    
    Returns:
        List[Dict[str, Any]]: A list of task dictionaries. Returns empty list if file not found or corrupted.
    """
    try:
        if not os.path.exists(FILE_PATH):
            return []
        with open(FILE_PATH, "r") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def save_tasks(tasks: List[Dict[str, Any]]) -> None:
    """
    Saves the provided task list to the JSON storage.
    
    Args:
        tasks (List[Dict[str, Any]]): The full list of tasks to persist.
    """
    with open(FILE_PATH, "w") as f:
        json.dump(tasks, f, indent=4)

def add_task(title: str, description: str, deadline: str, duration: str, priority: str) -> None:
    """
    Creates and persists a new task.
    
    Args:
        title (str): The concise name of the task.
        description (str): Detailed notes about the task.
        deadline (str): The expected completion time (e.g., HH:MM).
        duration (str): Estimated time required (e.g., in hours).
        priority (str): Task urgency level (High, Medium, Low).
    """
    tasks = load_tasks()
    task = {
        "id": len(tasks) + 1,
        "title": title,
        "description": description,
        "deadline": deadline,
        "duration": duration,
        "priority": priority,
        "completed": False,
        "created_at": str(datetime.now()),
        "completed_at": None
    }
    tasks.append(task)
    save_tasks(tasks)

def toggle_task(task_id: int, completed: bool) -> bool:
    """
    Updates the completion status of a specific task.
    
    Args:
        task_id (int): The unique identifier of the task.
        completed (bool): The new completion status.
        
    Returns:
        bool: True if the task was found and updated, False otherwise.
    """
    tasks = load_tasks()
    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = completed
            task["completed_at"] = str(datetime.now()) if completed else None
            save_tasks(tasks)
            return True
    return False

def mark_done(task_id: int) -> bool:
    """
    Legacy support for marking a task as done. Prefer toggle_task.
    """
    return toggle_task(task_id, True)
