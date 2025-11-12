import tkinter as tk
from tkinter import ttk, messagebox
from models.event_model import list_events
from models.participant_model import list_participants, add_participant_to_event

class RegistrationForm:
    def __init__(self, master, on_save=None):
        self.on_save = on_save
        self.win = tk.Toplevel(master)
        self.win.title("Inscrever Participante em Evento")
        self.win.geometry("400x250")
        self.win.resizable(False, False)

        # --- Campo Evento ---
        tk.Label(self.win, text="Selecione o Evento:").pack(anchor="w", padx=10, pady=(10, 0))
        self.event_combo = ttk.Combobox(self.win, state="readonly", width=40)
        self.event_combo.pack(padx=10, pady=5)

        events = list_events()
        self.events_dict = {f"{e[1]} ({e[2]})": e[0] for e in events}
        self.event_combo["values"] = list(self.events_dict.keys())

        # --- Campo Participante ---
        tk.Label(self.win, text="Selecione o Participante:").pack(anchor="w", padx=10, pady=(10, 0))
        self.participant_combo = ttk.Combobox(self.win, state="readonly", width=40)
        self.participant_combo.pack(padx=10, pady=5)

        participants = list_participants()
        self.part_dict = {f"{p[1]} ({p[2]})": p[0] for p in participants}
        self.participant_combo["values"] = list(self.part_dict.keys())

        # --- Botão salvar ---
        btn = tk.Button(
            self.win,
            text="➕ Inscrever",
            bg="#4caf50",
            fg="white",
            font=("Helvetica", 10, "bold"),
            command=self.save
        )
        btn.pack(pady=20)

    def save(self):
        """Inscreve o participante no evento."""
        event_name = self.event_combo.get()
        participant_name = self.participant_combo.get()

        if not event_name or not participant_name:
            messagebox.showwarning("Atenção", "Selecione um evento e um participante.")
            return

        event_id = self.events_dict[event_name]
        participant_id = self.part_dict[participant_name]

        success = add_participant_to_event(event_id, participant_id)
        if success:
            messagebox.showinfo("Sucesso", "Participante inscrito no evento!")
        else:
            messagebox.showwarning("Atenção", "Esse participante já está inscrito nesse evento.")

        if self.on_save:
            self.on_save()
        self.win.destroy()
