"""
scheduler.py
Provides intelligent task prioritization and scheduling logic.
Uses a multi-criteria sorting approach for professional task management.
"""
from typing import List, Dict, Any

def generate_schedule(tasks: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    Intelligently sorts and returns a list of pending tasks based on priority and deadline.
    
    Priority levels (High, Medium, Low) are numerically weighted for optimal sorting.
    
    Args:
        tasks (List[Dict[str, Any]]): The full list of loaded tasks.
        
    Returns:
        List[Dict[str, Any]]: A prioritized list of uncompleted tasks.
    """
    # Filtering for pending tasks only
    pending = [t for t in tasks if not t.get("completed", False)]
    
    # Priority mapping: lower numerical value results in higher placement
    priority_map = {
        "High": 0,
        "Medium": 1,
        "Low": 2
    }

    # Advanced sorting: Primary sort by Priority weight, Secondary by Deadline string
    pending.sort(key=lambda x: (
        priority_map.get(x.get("priority", "Medium"), 1), 
        x.get("deadline", "23:59")
    ))  

    schedule = []
    for task in pending:
        schedule.append({
            "id": task.get("id"),
            "title": task.get("title", "Untitled"),
            "duration": task.get("duration", "0"),
            "deadline": task.get("deadline", ""),
            "priority": task.get("priority", "Medium")
        })
    
    return schedule
