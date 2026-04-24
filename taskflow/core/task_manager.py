"""
task_manager.py
Handles the persistence and state management of tasks using a JSON backend.
Provides professional-grade task manipulation logic with strict typing.
"""
import json
import os
import logging
from datetime import datetime
from typing import List, Dict, Any, Optional

# Configure logging
logger = logging.getLogger(__name__)

# Determine file paths for cross-platform compatibility
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA_DIR = os.path.join(PROJECT_ROOT, "data")
FILE_PATH = os.path.join(DATA_DIR, "tasks.json")

# Ensure the data directory exists
try:
    os.makedirs(DATA_DIR, exist_ok=True)
except OSError as e:
    logger.error(f"Failed to create data directory: {e}")

def load_tasks() -> List[Dict[str, Any]]:
    """
    Loads tasks from the local JSON storage.
    
    Returns:
        List[Dict[str, Any]]: A list of task dictionaries. Returns empty list if file not found or corrupted.
    """
    try:
        if not os.path.exists(FILE_PATH):
            logger.info(f"Task file does not exist yet: {FILE_PATH}")
            return []
        
        with open(FILE_PATH, "r", encoding="utf-8") as f:
            tasks = json.load(f)
            logger.debug(f"Successfully loaded {len(tasks)} tasks from {FILE_PATH}")
            return tasks
            
    except json.JSONDecodeError as e:
        logger.error(f"Failed to parse tasks JSON: {e}")
        return []
    except IOError as e:
        logger.error(f"IO error while reading tasks: {e}")
        return []
    except Exception as e:
        logger.error(f"Unexpected error while loading tasks: {e}")
        return []

def save_tasks(tasks: List[Dict[str, Any]]) -> None:
    """
    Saves the provided task list to the JSON storage.
    
    Args:
        tasks (List[Dict[str, Any]]): The full list of tasks to persist.
        
    Raises:
        IOError: If the file cannot be written.
    """
    try:
        # Ensure directory exists before writing
        os.makedirs(DATA_DIR, exist_ok=True)
        
        with open(FILE_PATH, "w", encoding="utf-8") as f:
            json.dump(tasks, f, indent=4, ensure_ascii=False)
            logger.debug(f"Successfully saved {len(tasks)} tasks to {FILE_PATH}")
            
    except IOError as e:
        logger.error(f"IO error while saving tasks: {e}")
        raise IOError(f"Failed to save tasks: {e}") from e
    except Exception as e:
        logger.error(f"Unexpected error while saving tasks: {e}")
        raise

def add_task(title: str, description: str, deadline: str, duration: str, priority: str) -> None:
    """
    Creates and persists a new task.
    
    Args:
        title (str): The concise name of the task.
        description (str): Detailed notes about the task.
        deadline (str): The expected completion time (e.g., HH:MM).
        duration (str): Estimated time required (e.g., in hours).
        priority (str): Task urgency level (High, Medium, Low).
        
    Raises:
        ValueError: If task data is invalid.
        IOError: If the task cannot be saved.
    """
    try:
        tasks = load_tasks()
        
        # Generate unique ID (simple approach)
        max_id = max([t.get("id", 0) for t in tasks], default=0)
        task_id = max_id + 1
        
        task = {
            "id": task_id,
            "title": title,
            "description": description,
            "deadline": deadline,
            "duration": duration,
            "priority": priority,
            "completed": False,
            "created_at": datetime.now().isoformat(),
            "completed_at": None
        }
        
        tasks.append(task)
        save_tasks(tasks)
        logger.info(f"Task created: ID={task_id}, Title='{title}'")
        
    except IOError as e:
        logger.error(f"Failed to add task: {e}")
        raise
    except Exception as e:
        logger.error(f"Unexpected error while adding task: {e}")
        raise

def toggle_task(task_id: int, completed: bool) -> bool:
    """
    Updates the completion status of a specific task.
    
    Args:
        task_id (int): The unique identifier of the task.
        completed (bool): The new completion status.
        
    Returns:
        bool: True if the task was found and updated, False otherwise.
        
    Raises:
        IOError: If the task cannot be saved.
    """
    try:
        tasks = load_tasks()
        
        for task in tasks:
            if task["id"] == task_id:
                old_status = task.get("completed", False)
                task["completed"] = completed
                task["completed_at"] = datetime.now().isoformat() if completed else None
                
                save_tasks(tasks)
                logger.info(f"Task {task_id} status changed: {old_status} → {completed}")
                return True
        
        logger.warning(f"Task ID {task_id} not found for status update")
        return False
        
    except IOError as e:
        logger.error(f"Failed to toggle task {task_id}: {e}")
        raise
    except Exception as e:
        logger.error(f"Unexpected error while toggling task: {e}")
        raise

def mark_done(task_id: int) -> bool:
    """
    Legacy support for marking a task as done. Prefer toggle_task.
    """
    return toggle_task(task_id, True)


def delete_task(task_id: int) -> bool:
    """
    Deletes a task by its ID.
    
    Args:
        task_id (int): The unique identifier of the task.
        
    Returns:
        bool: True if the task was found and deleted, False otherwise.
        
    Raises:
        IOError: If the task cannot be saved.
    """
    try:
        tasks = load_tasks()
        original_length = len(tasks)
        tasks = [t for t in tasks if t["id"] != task_id]
        
        if len(tasks) < original_length:
            save_tasks(tasks)
            logger.info(f"Task {task_id} deleted")
            return True
        
        logger.warning(f"Task ID {task_id} not found for deletion")
        return False
        
    except IOError as e:
        logger.error(f"Failed to delete task {task_id}: {e}")
        raise


def get_task(task_id: int) -> Optional[Dict[str, Any]]:
    """
    Retrieves a specific task by ID.
    
    Args:
        task_id (int): The unique identifier of the task.
        
    Returns:
        Optional[Dict[str, Any]]: The task dictionary if found, None otherwise.
    """
    try:
        tasks = load_tasks()
        for task in tasks:
            if task["id"] == task_id:
                return task
        return None
    except Exception as e:
        logger.error(f"Error retrieving task {task_id}: {e}")
        return None


def get_completed_tasks() -> List[Dict[str, Any]]:
    """
    Retrieves all completed tasks.
    
    Returns:
        List[Dict[str, Any]]: A list of completed task dictionaries.
    """
    try:
        tasks = load_tasks()
        completed = [t for t in tasks if t.get("completed", False)]
        return completed
    except Exception as e:
        logger.error(f"Error retrieving completed tasks: {e}")
        return []


def get_pending_tasks() -> List[Dict[str, Any]]:
    """
    Retrieves all pending (incomplete) tasks.
    
    Returns:
        List[Dict[str, Any]]: A list of pending task dictionaries.
    """
    try:
        tasks = load_tasks()
        pending = [t for t in tasks if not t.get("completed", False)]
        return pending
    except Exception as e:
        logger.error(f"Error retrieving pending tasks: {e}")
        return []
