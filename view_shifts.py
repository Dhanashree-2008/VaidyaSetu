import tkinter as tk
from tkinter import ttk, messagebox
from DBconnect import DBConnection  # Your DB connect

class ViewShifts:
    def __init__(self, parent):
        self.db = DBConnection("localhost", "root", "Dhanu@6790", "hospital")

        self.window = tk.Toplevel(parent)
        self.window.title("Divekar Hospital - View Shifts")
        self.window.geometry("1000x600")
        self.window.configure(bg="#F5F5F5")
        self.window.resizable(False, False)

        self.roles = [
            "MD Physician", "Radiologist", "Senior Nurse", "Nurse",
            "Lab Technician", "Helper", "Receptionist/OPD Staff"
        ]

        self.gui_design()
        self.view_shifts()  # show all shifts by default

    def gui_design(self):
        # Header
        header = tk.Frame(self.window, bg="#227C9D", height=80)
        header.pack(fill="x")
        tk.Label(header, text="View Staff Shifts",
                 font=("Helvetica", 22, "bold"), fg="white", bg="#227C9D").place(relx=0.5, rely=0.5, anchor="center")
        tk.Frame(self.window, bg="#e68a3f", height=6).pack(fill="x")

        # ===== FILTER FRAME =====
        filter_frame = tk.Frame(self.window, bg="white", bd=3, relief="ridge")
        filter_frame.pack(pady=15, padx=20, fill="x")

        tk.Label(filter_frame, text="Filter by Role:", font=("Arial", 12), bg="white").grid(row=0, column=0, padx=10, pady=10)
        self.role_filter = ttk.Combobox(filter_frame, values=["All"] + self.roles, state="readonly", width=25)
        self.role_filter.grid(row=0, column=1, padx=10, pady=10)
        self.role_filter.set("All")

        tk.Label(filter_frame, text="Filter by Date (YYYY-MM-DD):", font=("Arial", 12), bg="white").grid(row=0, column=2, padx=10, pady=10)
        self.date_filter = ttk.Entry(filter_frame, width=25)
        self.date_filter.grid(row=0, column=3, padx=10, pady=10)

        tk.Button(filter_frame, text="Apply Filter", font=("Helvetica", 11, "bold"),
                  bg="#227C9D", fg="white", width=15, relief="flat",
                  command=self.view_shifts).grid(row=0, column=4, padx=10, pady=10)

        # ===== RESULTS TABLE =====
        style = ttk.Style()
        style.configure("Treeview", font=("Arial", 11), rowheight=28, background="white", fieldbackground="white")
        style.configure("Treeview.Heading", font=("Arial", 12, "bold"), foreground="#227C9D")

        self.tree = ttk.Treeview(self.window,
                                 columns=("id", "staff_name", "role", "shift_type", "shift_date", "created_at"),
                                 show="headings", height=20)

        for col, width in zip(
            ["id", "staff_name", "role", "shift_type", "shift_date", "created_at"],
            [50, 160, 130, 200, 130, 160]
        ):
            self.tree.heading(col, text=col.replace("_", " ").title())
            self.tree.column(col, width=width, anchor="center")

        self.tree.pack(padx=20, pady=15, fill="both", expand=True)

        # Footer
        tk.Label(self.window, text="Divekar Hospital • Est. 2024",
                 font=("Courier New", 11), fg="#227C9D", bg="#F5F5F5").pack(side="bottom", pady=10)

    # ===== View shifts with filter =====
    def view_shifts(self):
        cursor = self.db.get_cursor()
        try:
            role = self.role_filter.get()
            date_val = self.date_filter.get().strip()

            query = "SELECT id, staff_name, role, shift_type, shift_date, created_at FROM staff_shifts WHERE 1=1"
            params = []

            if role != "All":
                query += " AND role = %s"
                params.append(role)

            if date_val:
                query += " AND shift_date = %s"
                params.append(date_val)

            query += " ORDER BY shift_date DESC"
            cursor.execute(query, tuple(params))
            rows = cursor.fetchall()

            # Clear table
            for row in self.tree.get_children():
                self.tree.delete(row)

            # Insert rows
            for row in rows:
                self.tree.insert("", "end", values=row)

        except Exception as e:
            messagebox.showerror("Database Error", str(e))


# 👇 Run the UI
'''if __name__ == "__main__":
    root = tk.Tk()
    root.withdraw()
    app = ViewShifts(root)
    root.mainloop()
'''
