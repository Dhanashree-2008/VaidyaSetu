import tkinter as tk
from tkinter import messagebox, ttk
from DBconnect import DBConnection

BG_COLOR = "#f5f7fa"
HEADER_COLOR = "#B22222"
ROW_COLOR_1 = "#ffffff"
ROW_COLOR_2 = "#ffe6e6"
TEXT_COLOR = "#1a2b69"

class CancelledAppointments:
    def __init__(self, parent, db):
        self.root = tk.Toplevel(parent)
        self.root.title("Cancelled Appointments | Divekar Hospital")
        self.root.geometry("950x600")
        self.root.configure(bg=BG_COLOR)

        self.db = db
        self.cursor = self.db.get_cursor()

        self.setup_ui()
        self.load_appointments()

    def setup_ui(self):
        # Enhanced header
        header_frame = tk.Frame(self.root, bg=HEADER_COLOR, height=70)
        header_frame.pack(fill="x", pady=(0, 10))
        header_frame.pack_propagate(False)
        
        tk.Label(header_frame, text="❌ Cancelled Appointments (Today)", 
                font=("Helvetica", 22, "bold"), bg=HEADER_COLOR, fg="white").pack(pady=20)

        # Info label
        self.info_frame = tk.Frame(self.root, bg=BG_COLOR)
        self.info_frame.pack(fill="x", padx=20, pady=(0, 10))
        
        self.count_label = tk.Label(self.info_frame, text="Cancelled today: 0", 
                                  font=("Helvetica", 12, "bold"), bg=BG_COLOR, fg=HEADER_COLOR)
        self.count_label.pack(anchor="w")

        # Treeview with better container
        tree_frame = tk.Frame(self.root, bg="white", relief="solid", bd=1, padx=10, pady=10)
        tree_frame.pack(expand=True, fill="both", padx=20, pady=10)

        columns = ("appt_id", "patient_id", "patient_name", "doctor_name", "appt_date", "status")
        self.tree = ttk.Treeview(tree_frame, columns=columns, show="headings", height=20)
        
        scrollbar = ttk.Scrollbar(tree_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        for col in columns:
            self.tree.heading(col, text=col.replace("_", " ").title())
            self.tree.column(col, width=130, anchor="center")

        # Control buttons
        control_frame = tk.Frame(self.root, bg=BG_COLOR)
        control_frame.pack(fill="x", padx=20, pady=10)
        
        refresh_btn = tk.Button(control_frame, text="🔄 Refresh", bg=HEADER_COLOR, fg="white",
                              font=("Helvetica", 10, "bold"), command=self.load_appointments)
        refresh_btn.pack(side="left")
        self.create_hover_effect(refresh_btn, HEADER_COLOR, "#9b1c1c")

        close_btn = tk.Button(control_frame, text="Close", bg="#6c757d", fg="white",
                            font=("Helvetica", 10, "bold"), command=self.root.destroy)
        close_btn.pack(side="right")
        self.create_hover_effect(close_btn, "#6c757d", "#545b62")

        self.style_treeview()

    def style_treeview(self):
        style = ttk.Style()
        style.configure("Treeview", font=("Helvetica", 11), rowheight=28)
        style.configure("Treeview.Heading", font=("Helvetica", 12, "bold"), 
                       foreground=TEXT_COLOR, background="#f8d7da")
        style.map("Treeview", background=[("selected", "#ff9999")])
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
        for row in self.tree.get_children():
            self.tree.delete(row)
        try:
            query = """SELECT a.appt_id, a.patient_id, p.name, a.doctor_name, a.appt_date, a.status
                       FROM appointments a
                       JOIN patients p ON a.patient_id = p.patient_id
                       WHERE a.status='Cancelled' AND DATE(a.appt_date)=CURDATE()
                       ORDER BY a.appt_date"""
            self.cursor.execute(query)
            rows = self.cursor.fetchall()
            for idx, row in enumerate(rows):
                tag = "evenrow" if idx % 2 == 0 else "oddrow"
                self.tree.insert("", "end", values=row, tags=(tag,))
            
            self.count_label.config(text=f"Cancelled today: {len(rows)}")
            
        except Exception as e:
            messagebox.showerror("DB Error", str(e))

        self.root.after(5000, self.load_appointments)


if __name__ == "__main__":
    db = DBConnection("localhost", "root", "Dhanu@6790", "hospital")
    CancelledAppointments(None, db)