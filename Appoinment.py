import tkinter as tk
from tkinter import messagebox, ttk
from DBconnect import DBConnection

# 🎨 Colors
SIDEBAR_BG = "#227C9D"
HEADER_BG = "#1a2b69"
BUTTON_COLOR = "#e68a3f"
BUTTON_HOVER = "#cc7835"
BG_COLOR = "#f5f7fa"
TREE_ROW_1 = "#ffffff"
TREE_ROW_2 = "#f0f0f0"

class ReceptionistDashboard:
    def __init__(self, root):
        self.root = root
        self.root.title("Receptionist Dashboard | Divekar Hospital")
        self.root.geometry("1366x768")
        self.root.configure(bg=BG_COLOR)

        # Database
        self.db = DBConnection("localhost", "root", "Dhanu@6790", "hospital")
        self.cursor = self.db.get_cursor()

        # Sidebar
        self.sidebar()
        # Header & Main Table
        self.main_area()

        # Load appointments
        self.load_appointments()

    def sidebar(self):
        sidebar = tk.Frame(self.root, bg=SIDEBAR_BG, width=200)
        sidebar.pack(side="left", fill="y")

        tk.Label(sidebar, text="DIVEKAR\nHOSPITAL", bg=SIDEBAR_BG, fg="white",
                 font=("Helvetica", 18, "bold"), justify="center").pack(pady=50)

    def main_area(self):
        self.main_frame = tk.Frame(self.root, bg=BG_COLOR)
        self.main_frame.pack(side="left", expand=True, fill="both", padx=20, pady=20)

        tk.Label(self.main_frame, text="Today's Appointments",
                 font=("Helvetica", 22, "bold"), bg=BG_COLOR, fg=HEADER_BG).pack(anchor="nw", pady=(0,10))

        # Treeview for appointments
        columns = ("appt_id", "appt_date", "patient_id", "patient_name", "doctor_name", "status")
        self.tree = ttk.Treeview(self.main_frame, columns=columns, show="headings", height=20)

        # Define headings
        self.tree.heading("appt_id", text="ID")
        self.tree.heading("appt_date", text="Date")
        self.tree.heading("patient_id", text="Patient ID")
        self.tree.heading("patient_name", text="Patient Name")
        self.tree.heading("doctor_name", text="Doctor")
        self.tree.heading("status", text="Status")

        # Set column widths
        self.tree.column("appt_id", width=50, anchor="center")
        self.tree.column("appt_date", width=120, anchor="center")
        self.tree.column("patient_id", width=100, anchor="center")
        self.tree.column("patient_name", width=180, anchor="w")
        self.tree.column("doctor_name", width=150, anchor="w")
        self.tree.column("status", width=100, anchor="center")

        # Scrollbar
        scrollbar = ttk.Scrollbar(self.main_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscroll=scrollbar.set)
        scrollbar.pack(side="right", fill="y")
        self.tree.pack(fill="both", expand=True)

        # Bind double click to change status
        self.tree.bind("<Double-1>", self.on_row_double_click)

    def load_appointments(self):
        # Clear existing rows
        for row in self.tree.get_children():
            self.tree.delete(row)

        try:
            query = """
                SELECT a.appt_id, a.appt_date, p.patient_id, p.name, a.doctor_name, a.status
                FROM appointments a
                JOIN patients p ON a.patient_id = p.patient_id
                ORDER BY a.appt_date;
            """
            self.cursor.execute(query)
            rows = self.cursor.fetchall()
        except Exception as e:
            messagebox.showerror("Database Error", str(e))
            return

        # Insert rows into Treeview
        for i, (appt_id, appt_date, patient_id, patient_name, doctor_name, status) in enumerate(rows):
            tag = "evenrow" if i % 2 == 0 else "oddrow"
            self.tree.insert("", "end", values=(appt_id, appt_date, patient_id, patient_name, doctor_name, status),
                             tags=(tag,))
        
        # Tag styles for alternating colors
        self.tree.tag_configure("evenrow", background=TREE_ROW_1)
        self.tree.tag_configure("oddrow", background=TREE_ROW_2)

    def on_row_double_click(self, event):
        selected_item = self.tree.selection()
        if not selected_item:
            return
        item = self.tree.item(selected_item)
        appt_id, _, _, _, _, status = item["values"]

        # Popup to change status
        def update(new_status):
            try:
                self.cursor.execute("UPDATE appointments SET status=%s WHERE appt_id=%s",
                                    (new_status, appt_id))
                self.db.commit()
                self.load_appointments()
                popup.destroy()
            except Exception as e:
                messagebox.showerror("Database Error", str(e))

        popup = tk.Toplevel()
        popup.title("Update Status")
        popup.geometry("250x120")
        tk.Label(popup, text=f"Current status: {status}", font=("Arial",12)).pack(pady=10)
        tk.Button(popup, text="Done", bg=BUTTON_COLOR, fg="white", width=10,
                  command=lambda: update("Done")).pack(pady=5)
        tk.Button(popup, text="Cancel", bg="#d9534f", fg="white", width=10,
                  command=lambda: update("Cancelled")).pack()

if __name__ == "__main__":
    root = tk.Tk()
    app = ReceptionistDashboard(root)
    root.mainloop()
