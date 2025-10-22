import tkinter as tk
from tkinter import ttk, messagebox
from datetime import date
from DBconnect import DBConnection  # Tumhara provided DB connect

class ShiftManagement:
    def __init__(self,parent):
        self.db = DBConnection("localhost", "root", "Dhanu@6790", "hospital")
        self.parent=parent
        self.window = tk.Toplevel(self.parent)
        self.window.title("Divekar Hospital - Shift Management")
        self.window.geometry("1000x750")
        self.window.configure(bg="#F5F5F5")
        self.window.resizable(False, False)

        # ==== Staff categories ====
        self.categories = {
            "Doctors": ["Dr Girish Divekar", "Dr Namita Divekar"],
            "Nurses": [
                "Amita Praful Jadhav", "Radhika Ashish Dalvi", "Madhavi Naik",
                "Nisha Thakur", "Jyoti Gaded", "Jayshree Madvi",
                "Nikita Tandel", "Meenal Tambe"
            ],
            "Lab Technicians": ["Shilpa Patil", "Karishma Irani"],
            "Helpers": ["Anita Solanki", "Abhidnya Jadhav", "Manisha Tatkare", "Trupti Maali"],
            "Receptionist/OPD Staff": ["Geeta Patil", "Soni Pal", "Prajakta Solanki", "Veena Jain"]
        }

        # Map staff to role
        self.staff_role = {
            "Dr Girish Divekar": "MD Physician",
            "Dr Namita Divekar": "Radiologist",
            "Amita Praful Jadhav": "Senior Nurse",
            "Radhika Ashish Dalvi": "Nurse",
            "Madhavi Naik": "Nurse",
            "Nisha Thakur": "Nurse",
            "Jyoti Gaded": "Nurse",
            "Jayshree Madvi": "Nurse",
            "Nikita Tandel": "Nurse",
            "Meenal Tambe": "Nurse",
            "Shilpa Patil": "Lab Technician",
            "Karishma Irani": "Lab Technician",
            "Anita Solanki": "Helper",
            "Abhidnya Jadhav": "Helper",
            "Manisha Tatkare": "Helper",
            "Trupti Maali": "Helper",
            "Geeta Patil": "Receptionist/OPD Staff",
            "Soni Pal": "Receptionist/OPD Staff",
            "Prajakta Solanki": "Receptionist/OPD Staff",
            "Veena Jain": "Receptionist/OPD Staff"
        }

        self.gui_design()

    def gui_design(self):
        # Header
        header = tk.Frame(self.window, bg="#227C9D", height=80)
        header.pack(fill="x")
        tk.Label(header, text="Staff Shift Management",
                 font=("Helvetica", 22, "bold"), fg="white", bg="#227C9D").place(relx=0.5, rely=0.5, anchor="center")
        tk.Frame(self.window, bg="#e68a3f", height=6).pack(fill="x")

        page_title = tk.Label(self.window, text="🕒 Manage Staff Shifts",
                              font=("Georgia", 18, "bold"), fg="#e68a3f", bg="#F5F5F5")
        page_title.pack(pady=(20, 10))

        # ===== FILTER FRAME =====
        filter_frame = tk.Frame(self.window, bg="white", bd=3, relief="ridge")
        filter_frame.pack(pady=10, padx=20, fill="x")

        tk.Label(filter_frame, text="Filter by Category:", font=("Arial", 12), bg="white").grid(row=0, column=0, padx=10, pady=10)
        self.filter_category = ttk.Combobox(filter_frame, values=["All"] + list(self.categories.keys()), state="readonly", width=25)
        self.filter_category.grid(row=0, column=1, padx=10, pady=10)
        self.filter_category.set("All")

        tk.Label(filter_frame, text="Filter by Date (YYYY-MM-DD):", font=("Arial", 12), bg="white").grid(row=0, column=2, padx=10, pady=10)
        self.filter_date = ttk.Entry(filter_frame, width=25)
        self.filter_date.grid(row=0, column=3, padx=10, pady=10)

        tk.Button(filter_frame, text="Apply Filter", font=("Helvetica", 11, "bold"),
                  bg="#227C9D", fg="white", width=15, relief="flat",
                  command=self.view_shifts).grid(row=0, column=4, padx=10, pady=10)

        # ===== SHIFT FORM =====
        form_frame = tk.Frame(self.window, bg="white", bd=3, relief="ridge")
        form_frame.pack(pady=10, padx=20, fill="x")

        tk.Label(form_frame, text="Select Category:", font=("Arial", 12), bg="white").grid(row=0, column=0, padx=10, pady=10)
        self.category_combo = ttk.Combobox(form_frame, values=list(self.categories.keys()), state="readonly", width=25)
        self.category_combo.grid(row=0, column=1, padx=10, pady=10)
        self.category_combo.bind("<<ComboboxSelected>>", self.update_staff_dropdown)

        tk.Label(form_frame, text="Staff Name:", font=("Arial", 12), bg="white").grid(row=0, column=2, padx=10, pady=10)
        self.staff_name = ttk.Combobox(form_frame, values=[], state="readonly", width=25)
        self.staff_name.grid(row=0, column=3, padx=10, pady=10)
        self.staff_name.bind("<<ComboboxSelected>>", self.auto_set_role)

        tk.Label(form_frame, text="Role:", font=("Arial", 12), bg="white").grid(row=1, column=0, padx=10, pady=10)
        self.role = ttk.Combobox(form_frame, values=list(set(self.staff_role.values())), state="readonly", width=28)
        self.role.grid(row=1, column=1, padx=10, pady=10)

        tk.Label(form_frame, text="Shift Type:", font=("Arial", 12), bg="white").grid(row=1, column=2, padx=10, pady=10)
        self.shift_type = ttk.Combobox(form_frame, values=[
            "Morning (8 AM - 2 PM)",
            "Evening (2 PM - 8 PM)",
            "Night (8 PM - 8 AM)"
        ], state="readonly", width=25)
        self.shift_type.grid(row=1, column=3, padx=10, pady=10)

        tk.Label(form_frame, text="Shift Date (YYYY-MM-DD):", font=("Arial", 12), bg="white").grid(row=2, column=0, padx=10, pady=10)
        self.shift_date = ttk.Entry(form_frame, width=28)
        self.shift_date.insert(0, str(date.today()))
        self.shift_date.grid(row=2, column=1, padx=10, pady=10)

        # Buttons
        tk.Button(form_frame, text="Add Shift", font=("Helvetica", 11, "bold"),
                  bg="#e68a3f", fg="white", width=15, relief="flat",
                  command=self.add_shift).grid(row=3, column=1, pady=15)

        # ===== RESULTS TABLE =====
        style = ttk.Style()
        style.configure("Treeview", font=("Arial", 11), rowheight=28, background="white", fieldbackground="white")
        style.configure("Treeview.Heading", font=("Arial", 12, "bold"), foreground="#227C9D")

        self.tree = ttk.Treeview(self.window,
                                 columns=("id", "staff_name", "role", "shift_type", "shift_date", "created_at"),
                                 show="headings", height=15)

        self.tree.heading("id", text="ID")
        self.tree.heading("staff_name", text="Staff Name")
        self.tree.heading("role", text="Role")
        self.tree.heading("shift_type", text="Shift Type")
        self.tree.heading("shift_date", text="Date")
        self.tree.heading("created_at", text="Created At")

        self.tree.column("id", width=50, anchor="center")
        self.tree.column("staff_name", width=160, anchor="w")
        self.tree.column("role", width=130, anchor="center")
        self.tree.column("shift_type", width=200, anchor="center")
        self.tree.column("shift_date", width=130, anchor="center")
        self.tree.column("created_at", width=160, anchor="center")

        self.tree.pack(padx=20, pady=15, fill="both", expand=True)

        # Footer
        tk.Label(self.window, text="Divekar Hospital • Est. 2024",
                 font=("Courier New", 11), fg="#227C9D", bg="#F5F5F5").pack(side="bottom", pady=10)

    # ===== Update staff dropdown based on category =====
    def update_staff_dropdown(self, event=None):
        category = self.category_combo.get()
        if category in self.categories:
            self.staff_name['values'] = self.categories[category]
            self.staff_name.set('')
            self.role.set('')

    # ===== Auto set role based on staff selection =====
    def auto_set_role(self, event=None):
        staff = self.staff_name.get()
        role = self.staff_role.get(staff, "")
        if role:
            self.role.set(role)

    # ===== Add shift =====
    def add_shift(self):
        staff = self.staff_name.get()
        role = self.role.get()
        shift = self.shift_type.get()
        date_val = self.shift_date.get()

        if not all([staff, role, shift, date_val]):
            messagebox.showwarning("Warning", "Please fill all fields")
            return

        cursor = self.db.get_cursor()
        try:
            query = """INSERT INTO staff_shifts (staff_name, role, shift_type, shift_date)
                       VALUES (%s, %s, %s, %s)"""
            cursor.execute(query, (staff, role, shift, date_val))
            self.db.commit()   # ✅ Corrected here
            messagebox.showinfo("Success", "Shift added successfully!")
            self.view_shifts()
        except Exception as e:
            messagebox.showerror("Database Error", str(e))

    # ===== View shifts with filter =====
    def view_shifts(self):
        cursor = self.db.get_cursor()
        try:
            category_filter = self.filter_category.get()
            date_filter = self.filter_date.get().strip()

            query = "SELECT id, staff_name, role, shift_type, shift_date, created_at FROM staff_shifts WHERE 1=1"
            params = []

            if category_filter != "All":
                staff_list = self.categories.get(category_filter, [])
                if staff_list:
                    placeholders = ",".join(["%s"] * len(staff_list))
                    query += f" AND staff_name IN ({placeholders})"
                    params.extend(staff_list)

            if date_filter:
                query += " AND shift_date = %s"
                params.append(date_filter)

            query += " ORDER BY shift_date DESC"
            cursor.execute(query, tuple(params))
            rows = cursor.fetchall()

            for row in self.tree.get_children():
                self.tree.delete(row)

            for row in rows:
                self.tree.insert("", "end", values=row)
        except Exception as e:
            messagebox.showerror("Database Error", str(e))


# 👇 Run the UI
'''if __name__ == "__main__":
    root = tk.Tk()
    root.withdraw()
    app = ShiftManagement(root)
    root.mainloop()
'''