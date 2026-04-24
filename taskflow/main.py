"""
main.py
The entry point for the TaskFlow application.
Initializes the modern CustomTkinter environment and launches the Dashboard.
"""
import customtkinter as ctk
import logging
import os
from ui.dashboard import Dashboard

# Configure logging
log_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "logs")
os.makedirs(log_dir, exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(os.path.join(log_dir, "taskflow.log")),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)

def main():
    """Initialize and launch the TaskFlow application."""
    try:
        # Set the appearance and theme of the application
        ctk.set_appearance_mode("light")  # Options: "System", "Dark", "Light"
        ctk.set_default_color_theme("blue")  # Themes: "blue", "green", "dark-blue"

        logger.info("Starting TaskFlow application...")
        
        # Initialize the main root window
        root = ctk.CTk()
        root.title("Zenith Productivity - Smart Task Manager")
        root.geometry("450x700")
        
        logger.info("Window created successfully")
        
        # Initialize the Dashboard UI
        dashboard = Dashboard(root)
        
        logger.info("Dashboard initialized")

        # Start the application main loop
        root.mainloop()
        
    except Exception as e:
        logger.critical(f"Fatal error in main: {e}", exc_info=True)
        raise

if __name__ == "__main__":
    main()
