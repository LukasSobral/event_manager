from database.db_connection import init_db
import tkinter as tk
from ui.login_window import LoginWindow
from services.error_handler import setup_global_error_handler

setup_global_error_handler()

if __name__ == "__main__":
    init_db()
    root = tk.Tk()
    app = LoginWindow(root)
    root.mainloop()
