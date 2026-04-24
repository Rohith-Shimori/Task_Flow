"""
add_task.py
Provides a modal interface for adding new tasks.
Includes professional validation logic and utilizes custom UI components.
"""
import customtkinter as ctk
from tkinter import messagebox
from core.task_manager import add_task
from utils.helpers import validate_all_task_fields
from typing import Callable, Optional

class AddTask:
    """
    A modal Toplevel window for collecting task information.
    """
    def __init__(self, parent: ctk.CTk, on_save: Optional[Callable] = None):
        self.on_save = on_save
        self.window = ctk.CTkToplevel(parent)
        self.window.title("Create New Task")
        self.window.geometry("400x550")
        self.window.attributes('-topmost', True) # Keep on top of main window
        self.window.resizable(False, False)

        # Container frame
        self.container = ctk.CTkFrame(self.window)
        self.container.pack(fill="both", expand=True, padx=20, pady=20)

        self._build_ui()

    def _build_ui(self):
        """Constructs the input fields with modern styling."""
        
        # Title
        ctk.CTkLabel(self.container, text="Task Name:", font=("Manrope", 14)).pack(pady=(10, 5))
        self.title_entry = ctk.CTkEntry(self.container, placeholder_text="e.g., Code Review", width=300)
        self.title_entry.pack(pady=5)

        # Description
        ctk.CTkLabel(self.container, text="Notes (Optional):", font=("Manrope", 14)).pack(pady=(10, 5))
        self.description_entry = ctk.CTkEntry(self.container, placeholder_text="Additional details...", width=300)
        self.description_entry.pack(pady=5)

        # Deadline
        ctk.CTkLabel(self.container, text="Deadline (HH:MM):", font=("Manrope", 14)).pack(pady=(10, 5))
        self.deadline_entry = ctk.CTkEntry(self.container, placeholder_text="17:00", width=300)
        self.deadline_entry.insert(0, "17:00")
        self.deadline_entry.pack(pady=5)

        # Duration
        ctk.CTkLabel(self.container, text="Estimated Duration (hrs):", font=("Manrope", 14)).pack(pady=(10, 5))
        self.duration_entry = ctk.CTkEntry(self.container, placeholder_text="1.5", width=300)
        self.duration_entry.pack(pady=5)

        # Priority
        ctk.CTkLabel(self.container, text="Priority Level:", font=("Manrope", 14)).pack(pady=(10, 5))
        self.priority_cb = ctk.CTkComboBox(self.container, values=["High", "Medium", "Low"], width=300)
        self.priority_cb.set("Medium")
        self.priority_cb.pack(pady=5)

        # Action Buttons
        self.save_btn = ctk.CTkButton(
            self.container, 
            text="Save Task", 
            command=self.validate_and_save,
            font=("Manrope", 14, "bold"),
            fg_color="#10B981", # Professional emerald green
            hover_color="#059669",
            height=40
        )
        self.save_btn.pack(pady=(30, 10))

    def validate_and_save(self):
        """Performs comprehensive input validation before persisting the task."""
        title = self.title_entry.get().strip()
        description = self.description_entry.get().strip()
        deadline = self.deadline_entry.get().strip()
        duration = self.duration_entry.get().strip() or "0"
        priority = self.priority_cb.get()
        
        # Perform comprehensive validation
        is_valid, error_msg = validate_all_task_fields(
            title=title,
            description=description,
            deadline=deadline,
            duration=duration,
            priority=priority
        )
        
        if not is_valid:
            messagebox.showwarning("Validation Error", error_msg)
            return
        
        try:
            add_task(
                title=title,
                description=description,
                deadline=deadline,
                duration=duration,
                priority=priority
            )
            
            messagebox.showinfo("Success", f"Task '{title}' created successfully!")
            
            if self.on_save:
                self.on_save()
                
            self.window.destroy()
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save task: {str(e)}")
