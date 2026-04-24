"""
dashboard.py
The main user interface for the TaskFlow application.
Displays a prioritized list of tasks with interactive checkboxes and smart reminders.
"""
import customtkinter as ctk
from tkinter import messagebox
from core.task_manager import load_tasks, toggle_task
from core.scheduler import generate_schedule
from ui.add_task import AddTask

class Dashboard:
    """
    Manages the primary application view, including the task list and core interactions.
    """
    def __init__(self, root: ctk.CTk):
        self.root = root
        
        # Main container frame
        self.frame = ctk.CTkFrame(root, corner_radius=10)
        self.frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Header Section
        self.header = ctk.CTkLabel(
            self.frame, 
            text="Today's Plan", 
            font=("Manrope", 24, "bold")
        )
        self.header.pack(pady=(20, 10), padx=20, anchor="w")
        
        # Scrollable Task List
        self.task_container = ctk.CTkScrollableFrame(self.frame, fg_color="transparent")
        self.task_container.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Action Buttons
        self.add_btn = ctk.CTkButton(
            self.frame, 
            text="+ Quick Add Task", 
            command=self.open_add_task,
            font=("Manrope", 14, "bold"),
            height=45,
            fg_color="#0F172A",
            hover_color="#1E293B"
        )
        self.add_btn.pack(fill="x", padx=20, pady=10)
        
        self.reminder_btn = ctk.CTkButton(
            self.frame, 
            text="Check Smart Reminders", 
            command=self.check_reminders,
            font=("Manrope", 12),
            fg_color="transparent",
            text_color="#64748B",
            hover_color="#F1F5F9"
        )
        self.reminder_btn.pack(pady=(0, 20))
        
        self.refresh()
    
    def open_add_task(self):
        """Launches the modal AddTask window and ensures the dashboard refreshes on close."""
        add_win = AddTask(self.root, on_save=self.refresh)
    
    def refresh(self):
        """Clears and rebuilds the task list from persisted data."""
        # Clear existing task widgets
        for widget in self.task_container.winfo_children():
            widget.destroy()
            
        tasks = load_tasks()
        schedule = generate_schedule(tasks)

        if not schedule:
            no_task_lbl = ctk.CTkLabel(
                self.task_container, 
                text="No pending tasks. Great job!", 
                font=("Manrope", 13),
                text_color="gray"
            )
            no_task_lbl.pack(pady=40)
            return

        for item in schedule:
            self._create_task_item(item)
            
    def _create_task_item(self, item: dict):
        """Helper to build an individual interactive task row."""
        task_row = ctk.CTkFrame(self.task_container, fg_color="transparent")
        task_row.pack(fill="x", pady=5)
        
        # Checkbox for toggling completion
        # We use a lambda to pass the task ID
        cb = ctk.CTkCheckBox(
            task_row, 
            text=f"{item['title']} ({item['priority']})",
            font=("Manrope", 13),
            command=lambda tid=item['id']: self._toggle_completion(tid)
        )
        cb.pack(side="left", padx=10)
        
        # Deadline Label
        deadline_lbl = ctk.CTkLabel(
            task_row, 
            text=f"By {item['deadline']}", 
            font=("Manrope", 11),
            text_color="#3B82F6"
        )
        deadline_lbl.pack(side="right", padx=10)

    def _toggle_completion(self, task_id: int):
        """Updates task state and refreshes view."""
        # For simplicity in this demo, once checked it disappears from 'pending'
        toggle_task(task_id, True)
        self.root.after(200, self.refresh) # Slight delay for visual feedback

    def check_reminders(self):
        """Basic smart reminder logic to highlight high priority tasks."""
        tasks = load_tasks()
        high_priority = [t['title'] for t in tasks if t['priority'] == "High" and not t['completed']]
        
        if high_priority:
            messagebox.showinfo(
                "Smart Reminders", 
                f"Action Required:\n\n- " + "\n- ".join(high_priority)
            )
        else:
            messagebox.showinfo("Smart Reminders", "You're all caught up on critical tasks!")
