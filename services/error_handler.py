import traceback
from tkinter import messagebox

def handle_exception(exc_type, exc_value, exc_traceback):
    error_message = "".join(traceback.format_exception(exc_type, exc_value, exc_traceback))
    print("ERRO GLOBAL CAPTURADO:")
    print(error_message)
    messagebox.showerror("Erro Fatal", f"Ocorreu um erro inesperado:\n\n{exc_value}")

def setup_global_error_handler():
    import sys
    sys.excepthook = handle_exception
