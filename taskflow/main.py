"""
main.py
The entry point for the TaskFlow application.
Initializes the modern CustomTkinter environment and launches the Dashboard.
"""
import customtkinter as ctk
from ui.dashboard import Dashboard

def main():
    # Set the appearance and theme of the application
    ctk.set_appearance_mode("light")  # Options: "System" (standard), "Dark", "Light"
    ctk.set_default_color_theme("blue")  # Themes: "blue" (standard), "green", "dark-blue"

    # Initialize the main root window
    root = ctk.CTk()
    root.title("Zenith Productivity - Smart Task Manager")
    root.geometry("450x700")
    
    # Initialize the Dashboard UI
    # The dashboard now handles its own layout and sub-components
    dashboard = Dashboard(root)

    # Start the application main loop
    root.mainloop()

if __name__ == "__main__":
    main()
