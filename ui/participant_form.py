import tkinter as tk
from tkinter import ttk, messagebox

class ParticipantForm:
    def __init__(self, master, on_save, participant_data=None):
        """
        Formulário para criar ou editar participante.

        master: janela principal (root)
        on_save: função de callback a ser chamada ao clicar em salvar
        participant_data: dicionário com dados existentes (para edição)
        """
        self.on_save = on_save
        self.participant_data = participant_data or {}

        self.win = tk.Toplevel(master)
        self.win.title("Cadastro de Participante")
        self.win.geometry("400x300")
        self.win.resizable(False, False)

        # Campo Nome
        tk.Label(self.win, text="Nome completo:").pack(anchor="w", padx=10, pady=(10, 0))
        self.entry_name = tk.Entry(self.win, width=40)
        self.entry_name.pack(padx=10)

        # Campo Email
        tk.Label(self.win, text="E-mail:").pack(anchor="w", padx=10, pady=(10, 0))
        self.entry_email = tk.Entry(self.win, width=40)
        self.entry_email.pack(padx=10)

        # Campo Preferências
        tk.Label(self.win, text="Preferências (ex: IA, Web, Segurança):").pack(anchor="w", padx=10, pady=(10, 0))
        self.entry_pref = tk.Entry(self.win, width=40)
        self.entry_pref.pack(padx=10)

        # Botão Salvar
        save_btn = tk.Button(
            self.win,
            text="💾 Salvar",
            bg="#4caf50",
            fg="white",
            font=("Helvetica", 10, "bold"),
            command=self.save
        )
        save_btn.pack(pady=20)

        if self.participant_data:
            self.entry_name.insert(0, self.participant_data.get("full_name", ""))
            self.entry_email.insert(0, self.participant_data.get("email", ""))
            self.entry_pref.insert(0, self.participant_data.get("preferences", ""))

    def save(self):
        """Coleta os dados e chama o callback de salvar."""
        full_name = self.entry_name.get().strip()
        email = self.entry_email.get().strip()
        preferences = self.entry_pref.get().strip()

        if not full_name or not email:
            messagebox.showwarning("Atenção", "Preencha nome e e-mail.")
            return

        data = {
            "full_name": full_name,
            "email": email,
            "preferences": preferences
        }

        if self.participant_data.get("id"):
            data["id"] = self.participant_data["id"]

        self.on_save(data)
        self.win.destroy()
