import tkinter as tk
from tkinter import ttk, messagebox
from DBconnect import DBConnection

class PatientHistory:
    def __init__(self, parent):
        self.db = DBConnection("localhost", "root", "Dhanu@6790", "hospital")

        self.window = tk.Toplevel(parent)
        self.window.title("Divekar Hospital - Patient History")
        self.window.geometry("1200x650")
        self.window.configure(bg="#F5F5F5")
        self.window.resizable(False, False)

        self.gui_design()
        self.view_patients()  # show all patients by default

    def gui_design(self):
        # Header
        header = tk.Frame(self.window, bg="#227C9D", height=80)
        header.pack(fill="x")
        tk.Label(header, text="Patient History",
                 font=("Helvetica", 22, "bold"), fg="white", bg="#227C9D").place(relx=0.5, rely=0.5, anchor="center")
        tk.Frame(self.window, bg="#e68a3f", height=6).pack(fill="x")

        # ===== FILTER FRAME =====
        filter_frame = tk.Frame(self.window, bg="white", bd=3, relief="ridge")
        filter_frame.pack(pady=15, padx=20, fill="x")

        tk.Label(filter_frame, text="Patient ID:", font=("Arial", 12), bg="white").grid(row=0, column=0, padx=10, pady=10)
        self.id_entry = tk.Entry(filter_frame, width=20)
        self.id_entry.grid(row=0, column=1, padx=10, pady=10)

        tk.Label(filter_frame, text="Name:", font=("Arial", 12), bg="white").grid(row=0, column=2, padx=10, pady=10)
        self.name_entry = tk.Entry(filter_frame, width=25)
        self.name_entry.grid(row=0, column=3, padx=10, pady=10)

        tk.Label(filter_frame, text="Contact:", font=("Arial", 12), bg="white").grid(row=1, column=0, padx=10, pady=10)
        self.contact_entry = tk.Entry(filter_frame, width=20)
        self.contact_entry.grid(row=1, column=1, padx=10, pady=10)

        tk.Label(filter_frame, text="Date of Birth (YYYY-MM-DD):", font=("Arial", 12), bg="white").grid(row=1, column=2, padx=10, pady=10)
        self.dob_entry = tk.Entry(filter_frame, width=25)
        self.dob_entry.grid(row=1, column=3, padx=10, pady=10)

        tk.Button(filter_frame, text="Search", font=("Helvetica", 11, "bold"),
                  bg="#227C9D", fg="white", width=15, relief="flat",
                  command=self.view_patients).grid(row=2, column=1, columnspan=2, pady=15)

        # ===== RESULTS TABLE =====
        style = ttk.Style()
        style.configure("Treeview", font=("Arial", 11), rowheight=28, background="white", fieldbackground="white")
        style.configure("Treeview.Heading", font=("Arial", 12, "bold"), foreground="#227C9D")

        self.tree = ttk.Treeview(self.window,
                                 columns=("patient_id", "name", "contact", "age", "blood_group",
                                          "address", "gender", "dob", "problem", "created_at"),
                                 show="headings", height=20)

        for col, width in zip(
            ["patient_id", "name", "contact", "age", "blood_group",
             "address", "gender", "dob", "problem", "created_at"],
            [80, 150, 120, 50, 80, 200, 80, 100, 200, 160]
        ):
            self.tree.heading(col, text=col.replace("_", " ").title())
            self.tree.column(col, width=width, anchor="center")

        self.tree.pack(padx=20, pady=15, fill="both", expand=True)

        # Footer
        tk.Label(self.window, text="Divekar Hospital • Est. 2024",
                 font=("Courier New", 11), fg="#227C9D", bg="#F5F5F5").pack(side="bottom", pady=10)

    # ===== View patients with filter =====
    def view_patients(self):
        cursor = self.db.get_cursor()
        try:
            patient_id = self.id_entry.get().strip()
            name = self.name_entry.get().strip()
            contact = self.contact_entry.get().strip()
            dob = self.dob_entry.get().strip()

            query = "SELECT patient_id, name, contact, age, blood_group, address, gender, dob, problem, created_at FROM patients WHERE 1=1"
            params = []

            if patient_id:
                query += " AND patient_id = %s"
                params.append(patient_id)

            if name:
                query += " AND name LIKE %s"
                params.append(f"%{name}%")

            if contact:
                query += " AND contact LIKE %s"
                params.append(f"%{contact}%")

            if dob:
                query += " AND dob = %s"
                params.append(dob)

            query += " ORDER BY created_at DESC"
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
'''
if __name__ == "__main__":
    root = tk.Tk()
    root.withdraw()
    app = PatientHistory(root)
    root.mainloop()
'''
