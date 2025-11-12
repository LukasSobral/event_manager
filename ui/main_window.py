import tkinter as tk
from tkinter import ttk, messagebox
from models.event_model import (
    list_events,
    create_event,
    update_event,
    delete_event
)
from ui.event_form import EventForm 
from models.participant_model import list_participants
from ui.participant_form import ParticipantForm
from ui.registration_form import RegistrationForm
from ui.report_tab import ReportTab

class MainWindow:
    def __init__(self, root, user):
        self.root = root
        self.root.title("🎟️ Sistema de Gerenciamento de Eventos")
        self.root.geometry("900x550")
        self.root.resizable(False, False)
        self.root.configure(bg="#f0f0f0")
        self.user = user
        self.create_menu()
        
        self.create_widgets()

    def create_menu(self):
        menubar = tk.Menu(self.root)

        # === Menu Arquivo ===
        file_menu = tk.Menu(menubar, tearoff=0)
        file_menu.add_command(label="📄 Exportar Relatório", command=self.export_report)
        file_menu.add_separator()
        file_menu.add_command(label="🚪 Sair", command=self.root.quit)
        menubar.add_cascade(label="Arquivo", menu=file_menu)

        # === Menu Ajuda ===
        help_menu = tk.Menu(menubar, tearoff=0)
        help_menu.add_command(label="ℹ️ Sobre", command=self.show_about)
        menubar.add_cascade(label="Ajuda", menu=help_menu)

        self.root.config(menu=menubar)

    def create_widgets(self):
        # --- Título principal ---
        title = tk.Label(
            self.root,
            text="Sistema de Gerenciamento de Eventos",
            font=("Helvetica", 18, "bold"),
            bg="#f0f0f0",
            fg="#333"
        )
        title.pack(pady=15)

        # --- Controle de abas ---
        tab_control = ttk.Notebook(self.root)
        self.event_tab = ttk.Frame(tab_control)
        self.participant_tab = ttk.Frame(tab_control)
        self.report_tab = ReportTab(tab_control)
        
        tab_control.add(self.event_tab, text="Eventos")
        tab_control.add(self.participant_tab, text="Participantes")
        tab_control.add(self.report_tab, text="Relatórios")
        tab_control.pack(expand=1, fill="both")

        # Monta conteúdo de cada aba
        self.build_event_tab()
        self.build_participant_tab()
        self.event_tree.bind("<Double-1>", self.on_double_click_event)
                    

    def show_about(self):
        tk.messagebox.showinfo(
            "Sobre",
            "Sistema de Gerenciamento de Eventos\nVersão 1.0\n\nDesenvolvido por Lucas Sobral"
            )

    def export_report(self):
        from models.participant_model import list_participants
        from models.event_model import list_events
        import csv

        try:
            with open("relatorio_eventos.csv", "w", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerow(["ID", "Nome", "Data", "Tema"])
                for e in list_events():
                    writer.writerow(e)
            with open("relatorio_participantes.csv", "w", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerow(["ID", "Nome", "Email", "Preferências"])
                for p in list_participants():
                    writer.writerow(p)

            tk.messagebox.showinfo("Sucesso", "Relatórios exportados com sucesso!")
        except Exception as e:
            tk.messagebox.showerror("Erro", f"Falha ao exportar: {e}")

    # =========================================
    #   ABA EVENTOS
    # =========================================
    
    def build_event_tab(self):

        button_frame = tk.Frame(self.event_tab)
        button_frame.pack(fill="x", padx=10, pady=5)
        
        is_admin = self.user[2] == "admin"
        
        btn_new = tk.Button(
            button_frame,
            text="➕ Novo Evento",
            bg="#4caf50",
            fg="white",
            font=("Helvetica", 10, "bold"),
            command=self.on_new_event,
            state="normal" if is_admin else "disabled"
        )
        btn_new.pack(side="left", padx=5)
        
        is_admin = self.user[2] == "admin"
        btn_edit = tk.Button(
            button_frame,
            text="✏️ Editar",
            bg="#2196f3",
            fg="white",
            font=("Helvetica", 10, "bold"),
            command=self.on_edit_event,
            state="normal" if is_admin else "disabled"
            
        )   
        btn_edit.pack(side="left", padx=5)

        is_admin = self.user[2] == "admin"
        btn_delete = tk.Button(
            button_frame,
            text="🗑 Excluir",
            bg="#f44336",
            fg="white",
            font=("Helvetica", 10, "bold"),
            command=self.on_delete_event
        )
        btn_delete.pack(side="left", padx=5)

        btn_register = tk.Button(
            button_frame,
            text="👥 Inscrever Participante",
            bg="#9c27b0",
            fg="white",
            font=("Helvetica", 10, "bold"),
            command=self.on_register_participant
        )
        btn_register.pack(side="left", padx=5)

        columns = ("id", "name", "date", "theme")
        self.event_tree = ttk.Treeview(self.event_tab, columns=columns, show="headings")

        self.event_tree.heading("id", text="ID")
        self.event_tree.heading("name", text="Nome")
        self.event_tree.heading("date", text="Data")
        self.event_tree.heading("theme", text="Tema")

        self.event_tree.column("id", width=50)
        self.event_tree.column("name", width=250)
        self.event_tree.column("date", width=120)
        self.event_tree.column("theme", width=200)

        self.event_tree.pack(expand=True, fill="both", padx=10, pady=10)
        self.refresh_event_table()

    def on_double_click_event(self, event):
        """Abre uma janela mostrando os participantes do evento."""
        selected = self.event_tree.selection()
        if not selected:
            return

        values = self.event_tree.item(selected[0], "values")
        event_id, event_name = values[0], values[1]

        from models.participant_model import list_participants_by_event
        participants = list_participants_by_event(event_id)

        win = tk.Toplevel(self.root)
        win.title(f"Participantes de {event_name}")
        win.geometry("400x300")

        if not participants:
            tk.Label(win, text="Nenhum participante inscrito.").pack(pady=20)
            return

        listbox = tk.Listbox(win, width=50)
        for p in participants:
            listbox.insert(tk.END, f"{p[1]} ({p[2]})")
        listbox.pack(padx=10, pady=10, fill="both", expand=True)


    def refresh_event_table(self):
        """Recarrega os dados do banco na tabela de eventos."""
        
        for row in self.event_tree.get_children():
            self.event_tree.delete(row)

        for e in list_events():
            self.event_tree.insert("", tk.END, values=e)

    def on_register_participant(self):
        RegistrationForm(master=self.root, on_save=self.refresh_event_table)


    # =========================================
    #   AÇÕES DOS BOTÕES (EVENTOS)
    # =========================================
    def get_selected_event_id(self):
        """Pega o ID da linha selecionada na tabela de eventos."""
        selected = self.event_tree.selection()
        if not selected:
            return None

        values = self.event_tree.item(selected[0], "values")
        event_id = values[0] 
        return event_id

    def on_new_event(self):
        """Abrir formulário em branco para criar novo evento."""
        EventForm(
            master=self.root,
            on_save=self.handle_create_event
        )

    def on_edit_event(self):
        """Abrir formulário preenchido para editar o evento selecionado."""
        event_id = self.get_selected_event_id()
        if event_id is None:
            messagebox.showwarning("Atenção", "Selecione um evento para editar.")
            return

        selected = self.event_tree.selection()[0]
        values = self.event_tree.item(selected, "values")
        current_data = {
            "id": values[0],
            "name": values[1],
            "date": values[2],
            "theme": values[3],
        }

        EventForm(
            master=self.root,
            event_data=current_data,
            on_save=self.handle_update_event
        )

    def on_delete_event(self):
        """Deletar o evento selecionado."""
        event_id = self.get_selected_event_id()
        if event_id is None:
            messagebox.showwarning("Atenção", "Selecione um evento para excluir.")
            return

        resp = messagebox.askyesno("Confirmar", "Tem certeza que deseja excluir este evento?")
        if not resp:
            return

        delete_event(event_id)
        self.refresh_event_table()

    # ===== Callbacks que batem no banco =====
    def handle_create_event(self, data):
        """
        Recebe um dicionário com os dados do formulário
        e cria um evento no banco.
        """
        
        create_event(**data)
        self.refresh_event_table()

    def handle_update_event(self, data):
        """
        Recebe um dicionário com os dados EDITADOS.
        data contém 'id' + os outros campos.
        """
        event_id = data.pop("id")
        update_event(event_id, **data)
        self.refresh_event_table()

    # =========================================
    #   ABA PARTICIPANTES (só leitura por enquanto)
    # =========================================
    def build_participant_tab(self):
        # Barra de botões
        button_frame = tk.Frame(self.participant_tab)
        button_frame.pack(fill="x", padx=10, pady=5)

        btn_new = tk.Button(
            button_frame,
            text="➕ Novo Participante",
            bg="#4caf50",
            fg="white",
            font=("Helvetica", 10, "bold"),
            command=self.on_new_participant
        )
        btn_new.pack(side="left", padx=5)

        btn_edit = tk.Button(
            button_frame,
            text="✏️ Editar",
            bg="#2196f3",
            fg="white",
            font=("Helvetica", 10, "bold"),
            command=self.on_edit_participant
        )
        btn_edit.pack(side="left", padx=5)

        btn_delete = tk.Button(
            button_frame,
            text="🗑 Excluir",
            bg="#f44336",
            fg="white",
            font=("Helvetica", 10, "bold"),
            command=self.on_delete_participant
        )
        btn_delete.pack(side="left", padx=5)

        # Tabela
        columns = ("id", "full_name", "email", "preferences")
        self.participant_tree = ttk.Treeview(self.participant_tab, columns=columns, show="headings")

        self.participant_tree.heading("id", text="ID")
        self.participant_tree.heading("full_name", text="Nome completo")
        self.participant_tree.heading("email", text="E-mail")
        self.participant_tree.heading("preferences", text="Preferências")

        self.participant_tree.column("id", width=50)
        self.participant_tree.column("full_name", width=250)
        self.participant_tree.column("email", width=250)
        self.participant_tree.column("preferences", width=150)

        self.participant_tree.pack(expand=True, fill="both", padx=10, pady=10)

        self.refresh_participant_table()

    # =========================================
    #   AÇÕES DOS BOTÕES - PARTICIPANTES
    # =========================================
    def get_selected_participant_id(self):
        selected = self.participant_tree.selection()
        if not selected:
            return None
        values = self.participant_tree.item(selected[0], "values")
        return values[0]

    def on_new_participant(self):
        ParticipantForm(
            master=self.root,
            on_save=self.handle_create_participant
        )

    def on_edit_participant(self):
        pid = self.get_selected_participant_id()
        if pid is None:
            messagebox.showwarning("Atenção", "Selecione um participante para editar.")
            return

        selected = self.participant_tree.selection()[0]
        values = self.participant_tree.item(selected, "values")
        current_data = {
            "id": values[0],
            "full_name": values[1],
            "email": values[2],
            "preferences": values[3],
        }

        ParticipantForm(
            master=self.root,
            participant_data=current_data,
            on_save=self.handle_update_participant
        )

    def on_delete_participant(self):
        pid = self.get_selected_participant_id()
        if pid is None:
            messagebox.showwarning("Atenção", "Selecione um participante para excluir.")
            return

        resp = messagebox.askyesno("Confirmar", "Deseja realmente excluir este participante?")
        if not resp:
            return

        from models.participant_model import delete_participant
        delete_participant(pid)
        self.refresh_participant_table()

    # =========================================
    #   CALLBACKS PARA SALVAR NO BANCO
    # =========================================
    def handle_create_participant(self, data):
        from models.participant_model import create_participant
        create_participant(**data)
        self.refresh_participant_table()

    def handle_update_participant(self, data):
        from models.participant_model import update_participant
        pid = data.pop("id")
        update_participant(pid, **data)
        self.refresh_participant_table()

    def refresh_participant_table(self):
        from models.participant_model import list_participants
        for row in self.participant_tree.get_children():
            self.participant_tree.delete(row)

        for p in list_participants():
            self.participant_tree.insert("", tk.END, values=p)
