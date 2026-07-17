import sys
import os

# Add the workspace root to sys.path so that imports resolve correctly in all run conditions
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from ui.main_window import MainWindow

def main():
    """Application entry point with critical exception trapping to prevent silent crashes."""
    try:
        # Initialize and launch the main window
        app = MainWindow()
        app.mainloop()
    except Exception as e:
        # Format the crash details for troubleshooting
        import traceback
        error_msg = f"Fatal Error: Application failed to start.\n\nDetails:\n{str(e)}\n\n{traceback.format_exc()}"
        print(error_msg, file=sys.stderr)
        
        # Display a native Windows alert message box if tkinter can initialize
        try:
            import tkinter.messagebox as messagebox
            messagebox.showerror("QuickQR - Launch Failure", error_msg)
        except Exception:
            pass
        sys.exit(1)

if __name__ == "__main__":
    main()
