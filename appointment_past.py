import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
from DBconnect import DBConnection

BG_COLOR = "#f5f7fa"
HEADER_COLOR = "#227C9D"
TEXT_COLOR = "#1a2b69"
ROW_COLOR_1 = "#ffffff"
ROW_COLOR_2 = "#f0f4f8"
SELECT_COLOR = "#ffcc66"

class AllAppointments:
    def __init__(self, parent=None, db=None):
        self.root = tk.Toplevel(parent) if parent else tk.Tk()
        self.root.title("All Appointments | Divekar Hospital")
        self.root.geometry("1200x700")
        self.root.configure(bg=BG_COLOR)

        self.db = db if db else DBConnection("localhost", "root", "Dhanu@6790", "hospital")
        self.cursor = self.db.get_cursor()

        self.setup_ui()
        self.load_appointments()

        if not parent:
            self.root.mainloop()

    def setup_ui(self):
        # Header
        header_frame = tk.Frame(self.root, bg=HEADER_COLOR, height=60)
        header_frame.pack(fill="x")
        tk.Label(header_frame, text="📋 All Appointments", font=("Helvetica", 22, "bold"),
                 bg=HEADER_COLOR, fg="white").pack(pady=10)

        # Search area with improved layout
        search_frame = tk.Frame(self.root, bg=BG_COLOR, pady=15)
        search_frame.pack(fill="x", padx=20)

        # Search inputs
        search_container = tk.Frame(search_frame, bg="white", relief="solid", bd=1, padx=15, pady=10)
        search_container.pack(fill="x")

        tk.Label(search_container, text="Search by Name:", font=("Helvetica", 12),
                 bg="white", fg=TEXT_COLOR).grid(row=0, column=0, padx=10, sticky="w")
        self.name_entry = tk.Entry(search_container, font=("Helvetica", 12), width=25, relief="solid", bd=1)
        self.name_entry.grid(row=0, column=1, padx=10)

        tk.Label(search_container, text="Search by Date (YYYY-MM-DD):", font=("Helvetica", 12),
                 bg="white", fg=TEXT_COLOR).grid(row=0, column=2, padx=10, sticky="w")
        self.date_entry = tk.Entry(search_container, font=("Helvetica", 12), width=20, relief="solid", bd=1)
        self.date_entry.grid(row=0, column=3, padx=10)

        # Buttons with hover effects
        btn_frame = tk.Frame(search_container, bg="white")
        btn_frame.grid(row=0, column=4, padx=20)

        search_btn = tk.Button(btn_frame, text="🔍 Search", bg="#2a9d8f", fg="white", 
                             font=("Helvetica", 12, "bold"), padx=15,
                             command=self.search_appointments)
        search_btn.pack(side="left", padx=5)
        self.create_hover_effect(search_btn, "#2a9d8f", "#218838")

        reset_btn = tk.Button(btn_frame, text="Reset", bg="#e63946", fg="white", 
                            font=("Helvetica", 12, "bold"), padx=15,
                            command=self.load_appointments)
        reset_btn.pack(side="left", padx=5)
        self.create_hover_effect(reset_btn, "#e63946", "#c1121f")

        # Treeview with better styling
        table_frame = tk.Frame(self.root, bg=BG_COLOR, bd=2, relief="ridge", padx=20, pady=15)
        table_frame.pack(fill="both", expand=True)

        # Table info
        self.info_label = tk.Label(table_frame, text="Total appointments: 0", 
                                 font=("Helvetica", 11), bg=BG_COLOR, fg=TEXT_COLOR)
        self.info_label.pack(anchor="w", pady=(0, 10))

        # Treeview
        tree_container = tk.Frame(table_frame, bg="white")
        tree_container.pack(fill="both", expand=True)

        columns = ("appt_id", "patient_id", "patient_name", "doctor_name", "appt_date", "status")
        self.tree = ttk.Treeview(tree_container, columns=columns, show="headings", height=20)
        
        scrollbar = ttk.Scrollbar(tree_container, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        for col in columns:
            self.tree.heading(col, text=col.replace("_", " ").title())
            self.tree.column(col, width=150, anchor="center")

        # Enhanced styling
        self.style_treeview()

    def style_treeview(self):
        style = ttk.Style()
        style.configure("Treeview", font=("Helvetica", 11), rowheight=28)
        style.configure("Treeview.Heading", font=("Helvetica", 12, "bold"), 
                       foreground=TEXT_COLOR, background="#e9ecef")
        style.map("Treeview", background=[("selected", SELECT_COLOR)])
        
        self.tree.tag_configure("oddrow", background=ROW_COLOR_1)
        self.tree.tag_configure("evenrow", background=ROW_COLOR_2)

    def create_hover_effect(self, widget, normal_color, hover_color):
        def on_enter(e):
            widget.config(bg=hover_color)
        
        def on_leave(e):
            widget.config(bg=normal_color)
        
        widget.bind("<Enter>", on_enter)
        widget.bind("<Leave>", on_leave)

    def load_appointments(self):
        self._fetch_and_display("SELECT a.appt_id, a.patient_id, p.name, a.doctor_name, a.appt_date, a.status "
                                "FROM appointments a JOIN patients p ON a.patient_id = p.patient_id "
                                "ORDER BY a.appt_date DESC")

    def search_appointments(self):
        name = self.name_entry.get().strip()
        date_val = self.date_entry.get().strip()

        query = """SELECT a.appt_id, a.patient_id, p.name, a.doctor_name, a.appt_date, a.status
                   FROM appointments a
                   JOIN patients p ON a.patient_id = p.patient_id
                   WHERE 1=1"""
        params = []

        if name:
            query += " AND p.name LIKE %s"
            params.append(f"%{name}%")
        if date_val:
            try:
                datetime.strptime(date_val, "%Y-%m-%d")
                query += " AND DATE(a.appt_date) = %s"
                params.append(date_val)
            except ValueError:
                messagebox.showerror("Error", "Invalid date format. Use YYYY-MM-DD.")
                return

        query += " ORDER BY a.appt_date DESC"
        self._fetch_and_display(query, tuple(params))

    def _fetch_and_display(self, query, params=()):
        for row in self.tree.get_children():
            self.tree.delete(row)
        try:
            self.cursor.execute(query, params)
            rows = self.cursor.fetchall()
            for idx, row in enumerate(rows):
                tag = "evenrow" if idx % 2 == 0 else "oddrow"
                self.tree.insert("", "end", values=row, tags=(tag,))
            
            self.info_label.config(text=f"Total appointments: {len(rows)}")
            
        except Exception as e:
            messagebox.showerror("DB Error", str(e))


if __name__ == "__main__":
    AllAppointments()