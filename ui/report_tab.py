import tkinter as tk
from tkinter import ttk
from models.event_model import list_events
from models.participant_model import list_participants
from database.db_connection import get_connection

class ReportTab(ttk.Frame):
    def __init__(self, parent):
        super().__init__(parent)
        self.configure(padding=10)
        self.create_widgets()

    def create_widgets(self):
        title = tk.Label(
            self,
            text="📊 Relatórios e Estatísticas",
            font=("Helvetica", 16, "bold")
        )
        title.pack(pady=10)

        # Botão para atualizar
        refresh_btn = tk.Button(
            self,
            text="🔄 Atualizar",
            command=self.show_reports,
            bg="#2196f3",
            fg="white",
            font=("Helvetica", 10, "bold")
        )
        refresh_btn.pack(pady=5)

        self.text_box = tk.Text(self, width=80, height=20, wrap="word", state="disabled")
        self.text_box.pack(pady=10, fill="both", expand=True)

        self.show_reports()

    def show_reports(self):
        """Executa as consultas e mostra no campo de texto."""
        conn, cursor = get_connection()

        # Relatório 1: Totais simples
        cursor.execute("SELECT COUNT(*) FROM events")
        total_events = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM participants")
        total_participants = cursor.fetchone()[0]

        # Relatório 2: Temas mais populares
        cursor.execute("SELECT theme, COUNT(*) as qtd FROM events GROUP BY theme ORDER BY qtd DESC LIMIT 3")
        top_themes = cursor.fetchall()

        # Relatório 3: Eventos com mais inscrições
        cursor.execute("""
            SELECT e.name, COUNT(ep.participant_id) as inscritos
            FROM events e
            LEFT JOIN event_participants ep ON e.id = ep.event_id
            GROUP BY e.id
            ORDER BY inscritos DESC
            LIMIT 3
        """)
        top_events = cursor.fetchall()

        # Relatório 4: Participantes mais ativos
        cursor.execute("""
            SELECT p.full_name, COUNT(ep.event_id) as total
            FROM participants p
            JOIN event_participants ep ON p.id = ep.participant_id
            GROUP BY p.id
            ORDER BY total DESC
            LIMIT 3
        """)
        top_participants = cursor.fetchall()

        conn.close()

        # Montar texto
        report = []
        report.append(f"📅 Total de eventos: {total_events}")
        report.append(f"👥 Total de participantes: {total_participants}\n")

        report.append("🔥 Temas mais populares:")
        if top_themes:
            for theme, qtd in top_themes:
                report.append(f"  - {theme}: {qtd} evento(s)")
        else:
            report.append("  (Nenhum tema cadastrado)")

        report.append("\n🏆 Eventos com mais inscrições:")
        if top_events:
            for e, qtd in top_events:
                report.append(f"  - {e}: {qtd} participante(s)")
        else:
            report.append("  (Nenhum evento com inscrições)")

        report.append("\n💪 Participantes mais ativos:")
        if top_participants:
            for p, qtd in top_participants:
                report.append(f"  - {p}: {qtd} evento(s)")
        else:
            report.append("  (Nenhum participante inscrito ainda)")

        self.text_box.configure(state="normal")
        self.text_box.delete("1.0", tk.END)
        self.text_box.insert(tk.END, "\n".join(report))
        self.text_box.configure(state="disabled")
