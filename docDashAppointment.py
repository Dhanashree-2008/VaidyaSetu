import tkinter as tk
from tkinter import messagebox, ttk
from DBconnect import DBConnection

BG_COLOR = "#f5f7fa"
HEADER_COLOR = "#227C9D"
ROW_COLOR_1 = "#ffffff"
ROW_COLOR_2 = "#fbeae8"
TEXT_COLOR = "#1a2b69"

class PendingAppointments:
    def __init__(self, parent, db, doctor_name):
        self.root = tk.Toplevel(parent)
        self.root.title("Pending Appointments")
        self.root.geometry("950x600")
        self.root.configure(bg=BG_COLOR)

        self.db = db
        self.cursor = self.db.get_cursor()
        self.doctor_name = doctor_name  # Logged-in doctor

        self.setup_ui()
        self.load_appointments()

    def setup_ui(self):
        # ===== Header =====
        header_frame = tk.Frame(self.root, bg=HEADER_COLOR, height=60)
        header_frame.pack(fill="x")
        tk.Label(header_frame, text=f"Pending Appointments ({self.doctor_name})", font=("Helvetica", 22, "bold"),
                 bg=HEADER_COLOR, fg="white").pack(pady=10)

        # ===== Tree Frame =====
        tree_frame = tk.Frame(self.root, bg=BG_COLOR)
        tree_frame.pack(expand=True, fill="both", padx=20, pady=(20, 10))

        columns = ("appt_id", "patient_id", "patient_name", "doctor_name", "appt_date", "status")
        self.tree = ttk.Treeview(tree_frame, columns=columns, show="headings", height=20)
        self.tree.pack(side="left", fill="both", expand=True)

        scrollbar = ttk.Scrollbar(tree_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscroll=scrollbar.set)
        scrollbar.pack(side="right", fill="y")

        for col in columns:
            self.tree.heading(col, text=col.replace("_", " ").title())
            self.tree.column(col, width=130, anchor="center")

        style = ttk.Style()
        style.configure("Treeview", font=("Helvetica", 11), rowheight=28)
        style.configure("Treeview.Heading", font=("Helvetica", 12, "bold"), foreground=TEXT_COLOR)
        style.map("Treeview", background=[("selected", "#ff9999")])
        self.tree.tag_configure("oddrow", background=ROW_COLOR_1)
        self.tree.tag_configure("evenrow", background=ROW_COLOR_2)

        # ===== Buttons =====
        btn_frame = tk.Frame(self.root, bg=BG_COLOR)
        btn_frame.pack(fill="x", pady=(5, 15))

        self.done_btn = tk.Button(btn_frame, text="✔ Mark as Done", bg="#4CAF50", fg="white",
                                  font=("Helvetica", 12, "bold"), relief="flat",
                                  command=self.mark_done)
        self.done_btn.pack(side="left", padx=60, ipadx=10, ipady=5)

        self.cancel_btn = tk.Button(btn_frame, text="❌ Cancel Appointment", bg="#e63946", fg="white",
                                    font=("Helvetica", 12, "bold"), relief="flat",
                                    command=self.cancel_appointment)
        self.cancel_btn.pack(side="left", padx=40, ipadx=10, ipady=5)

    def load_appointments(self):
        for row in self.tree.get_children():
            self.tree.delete(row)
        try:
            query = """SELECT a.appt_id, a.patient_id, p.name, a.doctor_name, a.appt_date, a.status
                       FROM appointments a
                       JOIN patients p ON a.patient_id = p.patient_id
                       WHERE a.status='Pending' AND DATE(a.appt_date)=CURDATE()
                       AND a.doctor_name=%s
                       ORDER BY a.appt_date"""
            self.cursor.execute(query, (self.doctor_name,))
            rows = self.cursor.fetchall()
            for idx, row in enumerate(rows):
                tag = "evenrow" if idx % 2 == 0 else "oddrow"
                self.tree.insert("", "end", values=row, tags=(tag,))
        except Exception as e:
            messagebox.showerror("DB Error", str(e))

        self.root.after(5000, self.load_appointments)

    def mark_done(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("No Selection", "Please select an appointment first.")
            return
        appt_id = self.tree.item(selected[0], "values")[0]
        try:
            self.cursor.execute("UPDATE appointments SET status='Done' WHERE appt_id=%s", (appt_id,))
            self.db.commit()
            messagebox.showinfo("Success", "Appointment marked as Done ✅")
            self.load_appointments()
        except Exception as e:
            messagebox.showerror("DB Error", str(e))

    def cancel_appointment(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("No Selection", "Please select an appointment first.")
            return
        appt_id = self.tree.item(selected[0], "values")[0]
        confirm = messagebox.askyesno("Confirm", "Are you sure you want to cancel this appointment?")
        if not confirm:
            return
        try:
            self.cursor.execute("UPDATE appointments SET status='Cancelled' WHERE appt_id=%s", (appt_id,))
            self.db.commit()
            messagebox.showinfo("Cancelled", "Appointment cancelled ❌")
            self.load_appointments()
        except Exception as e:
            messagebox.showerror("DB Error", str(e))
