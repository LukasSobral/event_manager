import tkinter as tk
from tkinter import messagebox
from models.user_model import authenticate
from ui.main_window import MainWindow

class LoginWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("Login - Sistema de Eventos")
        self.root.geometry("300x200")
        self.root.resizable(False, False)

        tk.Label(root, text="Usuário:").pack(pady=(20, 5))
        self.entry_user = tk.Entry(root, width=25)
        self.entry_user.pack()

        tk.Label(root, text="Senha:").pack(pady=5)
        self.entry_pass = tk.Entry(root, width=25, show="*")
        self.entry_pass.pack()

        tk.Button(
            root,
            text="Entrar",
            bg="#4caf50",
            fg="white",
            font=("Helvetica", 10, "bold"),
            command=self.login
        ).pack(pady=15)

    def login(self):
        username = self.entry_user.get().strip()
        password = self.entry_pass.get().strip()

        user = authenticate(username, password)
        if user:
            messagebox.showinfo("Bem-vindo", f"Olá, {user[1]}!")
            self.root.destroy()


            main_root = tk.Tk()
            MainWindow(main_root, user)
            main_root.mainloop()
        else:
            messagebox.showerror("Erro", "Usuário ou senha inválidos.")
