"""
helpers.py
Utility functions for data validation, formatting, and common operations.
"""
import re
from typing import Tuple, Optional


def validate_deadline_format(deadline: str) -> Tuple[bool, str]:
    """
    Validates that the deadline follows HH:MM format.
    
    Args:
        deadline (str): The deadline string to validate.
        
    Returns:
        Tuple[bool, str]: (is_valid, error_message)
                         Returns (True, "") if valid, (False, error_msg) if invalid.
    """
    if not deadline or not deadline.strip():
        return False, "Deadline cannot be empty."
    
    pattern = r"^([01]\d|2[0-3]):[0-5]\d$"
    if not re.match(pattern, deadline.strip()):
        return False, "Deadline must be in HH:MM format (e.g., 17:00)."
    
    return True, ""


def validate_duration(duration: str) -> Tuple[bool, str]:
    """
    Validates that the duration is a valid number.
    
    Args:
        duration (str): The duration string to validate.
        
    Returns:
        Tuple[bool, str]: (is_valid, error_message)
    """
    if not duration or not duration.strip():
        return True, ""  # Optional field
    
    try:
        value = float(duration.strip())
        if value < 0:
            return False, "Duration must be a positive number."
        return True, ""
    except ValueError:
        return False, "Duration must be a valid number (e.g., 1.5)."


def validate_priority(priority: str) -> Tuple[bool, str]:
    """
    Validates that the priority is one of the allowed values.
    
    Args:
        priority (str): The priority level to validate.
        
    Returns:
        Tuple[bool, str]: (is_valid, error_message)
    """
    valid_priorities = ["High", "Medium", "Low"]
    if priority not in valid_priorities:
        return False, f"Priority must be one of: {', '.join(valid_priorities)}."
    return True, ""


def validate_task_title(title: str) -> Tuple[bool, str]:
    """
    Validates that the task title is non-empty and reasonable length.
    
    Args:
        title (str): The task title to validate.
        
    Returns:
        Tuple[bool, str]: (is_valid, error_message)
    """
    if not title or not title.strip():
        return False, "Task title cannot be empty."
    
    if len(title.strip()) > 200:
        return False, "Task title must be less than 200 characters."
    
    return True, ""


def format_duration_hours(duration: str) -> str:
    """
    Formats duration as hours with proper suffix.
    
    Args:
        duration (str): Duration value.
        
    Returns:
        str: Formatted duration string (e.g., "1.5 hrs").
    """
    try:
        value = float(duration) if duration else 0
        if value == 0:
            return "TBD"
        elif value == 1:
            return "1 hr"
        else:
            return f"{value} hrs"
    except ValueError:
        return "TBD"


def get_priority_color(priority: str) -> str:
    """
    Returns a color code for priority level for UI purposes.
    
    Args:
        priority (str): Priority level (High, Medium, Low).
        
    Returns:
        str: Hex color code or descriptive color name.
    """
    colors = {
        "High": "#EF4444",      # Red
        "Medium": "#F59E0B",    # Amber
        "Low": "#10B981"        # Green
    }
    return colors.get(priority, "#64748B")  # Slate gray default


def validate_all_task_fields(
    title: str,
    description: str,
    deadline: str,
    duration: str,
    priority: str
) -> Tuple[bool, Optional[str]]:
    """
    Validates all task fields comprehensively.
    
    Args:
        title: Task title
        description: Task description
        deadline: Task deadline (HH:MM format)
        duration: Task duration (hours)
        priority: Task priority level
        
    Returns:
        Tuple[bool, Optional[str]]: (all_valid, error_message)
    """
    # Validate title
    is_valid, msg = validate_task_title(title)
    if not is_valid:
        return False, msg
    
    # Validate deadline
    is_valid, msg = validate_deadline_format(deadline)
    if not is_valid:
        return False, msg
    
    # Validate duration
    is_valid, msg = validate_duration(duration)
    if not is_valid:
        return False, msg
    
    # Validate priority
    is_valid, msg = validate_priority(priority)
    if not is_valid:
        return False, msg
    
    return True, None
