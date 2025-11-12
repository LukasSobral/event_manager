import tkinter as tk
from tkinter import ttk, messagebox

class EventForm:
    def __init__(self, master, on_save, event_data=None):
        """
        master: janela pai (root)
        on_save: função que será chamada ao salvar (callback)
        event_data: dados do evento se for edição, exemplo:
            {
                "id": 1,
                "name": "AI Summit",
                "date": "2025-07-12",
                "theme": "Inteligência Artificial"
            }
        """
        self.on_save = on_save
        self.event_data = event_data or {}

        # Janela filha (modal)
        self.win = tk.Toplevel(master)
        self.win.title("Cadastro de Evento")
        self.win.geometry("400x250")
        self.win.resizable(False, False)

        # Campos de formulário
        tk.Label(self.win, text="Nome do evento:").pack(anchor="w", padx=10, pady=(10, 0))
        self.entry_name = tk.Entry(self.win, width=40)
        self.entry_name.pack(padx=10)

        tk.Label(self.win, text="Data (AAAA-MM-DD):").pack(anchor="w", padx=10, pady=(10, 0))
        self.entry_date = tk.Entry(self.win, width=20)
        self.entry_date.pack(padx=10)

        tk.Label(self.win, text="Tema:").pack(anchor="w", padx=10, pady=(10, 0))
        self.entry_theme = tk.Entry(self.win, width=30)
        self.entry_theme.pack(padx=10)

        # Botão salvar
        save_btn = tk.Button(
            self.win,
            text="💾 Salvar",
            bg="#4caf50",
            fg="white",
            font=("Helvetica", 10, "bold"),
            command=self.save
        )
        save_btn.pack(pady=20)

        # Se for edição, pré-preencher
        if self.event_data:
            self.entry_name.insert(0, self.event_data.get("name", ""))
            self.entry_date.insert(0, self.event_data.get("date", ""))
            self.entry_theme.insert(0, self.event_data.get("theme", ""))

    def save(self):
        """Coleta os dados digitados e chama o callback on_save."""
        name = self.entry_name.get().strip()
        date = self.entry_date.get().strip()
        theme = self.entry_theme.get().strip()

        # validação simples
        if not name or not date or not theme:
            messagebox.showwarning("Atenção", "Preencha todos os campos.")
            return

        data = {
            "name": name,
            "date": date,
            "theme": theme,
        }

        if self.event_data.get("id"):
            data["id"] = self.event_data["id"]

        self.on_save(data)

        self.win.destroy()
