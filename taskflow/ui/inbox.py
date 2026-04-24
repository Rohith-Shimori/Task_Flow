"""
inbox.py
Provides a view for completed tasks and task history.
"""
import customtkinter as ctk
from tkinter import messagebox
from core.task_manager import get_completed_tasks, delete_task
from typing import Optional, Callable


class Inbox:
    """
    Displays a list of completed tasks with archive and delete functionality.
    """
    def __init__(self, root: ctk.CTk, on_close: Optional[Callable] = None):
        """
        Initialize the Inbox window.
        
        Args:
            root: Parent window
            on_close: Optional callback when window closes
        """
        self.on_close = on_close
        self.window = ctk.CTkToplevel(root)
        self.window.title("Task Archive - Completed Tasks")
        self.window.geometry("500x600")
        self.window.resizable(True, True)
        
        # Configure grid for responsive layout
        self.window.grid_rowconfigure(0, weight=1)
        self.window.grid_columnconfigure(0, weight=1)
        
        # Setup the UI
        self._build_ui()
        
        # Handle window close event
        self.window.protocol("WM_DELETE_WINDOW", self._on_window_close)
    
    def _build_ui(self):
        """Constructs the UI layout."""
        # Main container
        self.container = ctk.CTkFrame(self.window)
        self.container.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Header
        header = ctk.CTkLabel(
            self.container,
            text="✓ Completed Tasks",
            font=("Manrope", 22, "bold")
        )
        header.pack(pady=(0, 15), anchor="w")
        
        # Info label
        info = ctk.CTkLabel(
            self.container,
            text="View and manage your completed tasks",
            font=("Manrope", 12),
            text_color="#64748B"
        )
        info.pack(pady=(0, 15), anchor="w")
        
        # Scrollable completed tasks list
        self.tasks_container = ctk.CTkScrollableFrame(
            self.container,
            fg_color="transparent"
        )
        self.tasks_container.pack(fill="both", expand=True, pady=10)
        
        # Action buttons
        button_frame = ctk.CTkFrame(self.container, fg_color="transparent")
        button_frame.pack(fill="x", pady=(15, 0))
        
        refresh_btn = ctk.CTkButton(
            button_frame,
            text="Refresh",
            command=self.refresh,
            font=("Manrope", 12),
            height=35,
            fg_color="#3B82F6",
            hover_color="#1E40AF"
        )
        refresh_btn.pack(side="left", padx=5)
        
        close_btn = ctk.CTkButton(
            button_frame,
            text="Close",
            command=self._on_window_close,
            font=("Manrope", 12),
            height=35,
            fg_color="#6B7280",
            hover_color="#374151"
        )
        close_btn.pack(side="right", padx=5)
        
        # Load completed tasks
        self.refresh()
    
    def refresh(self):
        """Refreshes the list of completed tasks."""
        # Clear existing widgets
        for widget in self.tasks_container.winfo_children():
            widget.destroy()
        
        completed_tasks = get_completed_tasks()
        
        if not completed_tasks:
            no_tasks = ctk.CTkLabel(
                self.tasks_container,
                text="No completed tasks yet. Keep working!",
                font=("Manrope", 13),
                text_color="#94A3B8"
            )
            no_tasks.pack(pady=40)
            return
        
        for task in completed_tasks:
            self._create_task_item(task)
    
    def _create_task_item(self, task: dict):
        """Creates a task display widget."""
        task_frame = ctk.CTkFrame(
            self.tasks_container,
            fg_color="#F1F5F9",
            corner_radius=8
        )
        task_frame.pack(fill="x", pady=8, padx=5)
        
        # Main content area
        content_frame = ctk.CTkFrame(task_frame, fg_color="transparent")
        content_frame.pack(fill="x", padx=12, pady=10)
        
        # Title with checkmark
        title_label = ctk.CTkLabel(
            content_frame,
            text=f"✓ {task['title']}",
            font=("Manrope", 13, "bold"),
            text_color="#10B981"
        )
        title_label.pack(anchor="w", pady=(0, 5))
        
        # Details row
        details_frame = ctk.CTkFrame(content_frame, fg_color="transparent")
        details_frame.pack(fill="x", pady=5)
        
        if task.get('description'):
            desc = ctk.CTkLabel(
                details_frame,
                text=f"Notes: {task['description'][:50]}...",
                font=("Manrope", 11),
                text_color="#64748B"
            )
            desc.pack(anchor="w")
        
        # Footer with metadata
        footer_frame = ctk.CTkFrame(content_frame, fg_color="transparent")
        footer_frame.pack(fill="x", pady=(5, 0))
        
        completed_at = task.get('completed_at', 'Unknown')
        footer = ctk.CTkLabel(
            footer_frame,
            text=f"Completed: {completed_at}",
            font=("Manrope", 10),
            text_color="#94A3B8"
        )
        footer.pack(anchor="w")
        
        # Action buttons
        button_frame = ctk.CTkFrame(task_frame, fg_color="transparent")
        button_frame.pack(fill="x", padx=12, pady=(0, 10))
        
        delete_btn = ctk.CTkButton(
            button_frame,
            text="Delete",
            command=lambda tid=task['id']: self._delete_task(tid),
            font=("Manrope", 11),
            width=80,
            height=28,
            fg_color="#EF4444",
            hover_color="#DC2626"
        )
        delete_btn.pack(side="left", padx=3)
    
    def _delete_task(self, task_id: int):
        """Deletes a completed task."""
        if messagebox.askyesno("Confirm Delete", "Are you sure you want to permanently delete this task?"):
            try:
                if delete_task(task_id):
                    messagebox.showinfo("Success", "Task deleted successfully!")
                    self.refresh()
                else:
                    messagebox.showerror("Error", "Task not found.")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to delete task: {str(e)}")
    
    def _on_window_close(self):
        """Handles window close event."""
        if self.on_close:
            self.on_close()
        self.window.destroy()

