from DBconnect import DBConnection
from tkinter import *
from tkinter.ttk import Treeview, Style, Combobox
from tkinter import messagebox
from datetime import date

class ReceptionistBedView:
    def __init__(self):
        self.root = Tk()
        self.root.title("Receptionist Dashboard | Bed Management")
        self.root.geometry("950x700")
        self.root.configure(bg="#f5f5f5")

        # DB connection
        self.db = DBConnection("localhost", "root", "Dhanu@6790", "hospital")
        self.cursor = self.db.get_cursor()

        # Treeview style
        self.style = Style()
        self.style.configure("Treeview.Heading", font=("Arial", 11, "bold"), foreground="#227C9D")
        self.style.configure("Treeview", font=("Arial", 10), rowheight=28)
        self.style.map('Treeview', background=[('selected', '#227C9D')], foreground=[('selected', 'white')])

        self.gui_design()
        self.load_bed_status()
        self.load_available_beds()
        self.auto_refresh()
        self.root.mainloop()

    def gui_design(self):
        # Header
        header = Frame(self.root, bg="#227C9D", height=60)
        header.pack(fill="x")
        Label(header, text="🏥 Receptionist | Bed Management", font=("Georgia", 16, "bold"),
              fg="white", bg="#227C9D").pack(pady=10)

        # Form Frame
        form_frame = Frame(self.root, bg="white", bd=2, relief="ridge", padx=20, pady=20)
        form_frame.pack(pady=15, fill="x", padx=20)

        # Bed selection dropdown
        Label(form_frame, text="🛏 Available Bed:", font=("Arial", 12), bg="white").grid(row=0, column=0, sticky="w", pady=5)
        self.bed_box = Combobox(form_frame, width=25, state="readonly", font=("Arial", 11))
        self.bed_box.grid(row=0, column=1, pady=5, padx=10)

        # Patient Name
        Label(form_frame, text="Patient Name:", font=("Arial", 12), bg="white").grid(row=1, column=0, sticky="w", pady=5)
        self.name_entry = Entry(form_frame, width=25, font=("Arial", 11))
        self.name_entry.grid(row=1, column=1, pady=5)

        # Age
        Label(form_frame, text="Age:", font=("Arial", 12), bg="white").grid(row=2, column=0, sticky="w", pady=5)
        self.age_entry = Entry(form_frame, width=25, font=("Arial", 11))
        self.age_entry.grid(row=2, column=1, pady=5)

        # Disease
        Label(form_frame, text="Disease:", font=("Arial", 12), bg="white").grid(row=3, column=0, sticky="w", pady=5)
        self.disease_entry = Entry(form_frame, width=25, font=("Arial", 11))
        self.disease_entry.grid(row=3, column=1, pady=5)

        # Buttons
        admit_btn = Button(form_frame, text="Admit Patient", bg="#227C9D", fg="white",
                           font=("Arial", 11, "bold"), relief="flat", padx=10, command=self.admit_patient)
        admit_btn.grid(row=4, column=0, pady=10, sticky="ew", padx=(0,5))

        fetch_btn = Button(form_frame, text="Fetch Patient", bg="#1e90ff", fg="white",
                           font=("Arial", 11, "bold"), relief="flat", padx=10, command=self.fetch_patient)
        fetch_btn.grid(row=4, column=1, pady=10, sticky="ew", padx=(5,0))

        # Hover effect
        for btn in [admit_btn, fetch_btn]:
            btn.bind("<Enter>", lambda e, b=btn: b.config(bg="#104e8b") if b==fetch_btn else b.config(bg="#1e5e7e"))
            btn.bind("<Leave>", lambda e, b=btn: b.config(bg="#1e90ff") if b==fetch_btn else b.config(bg="#227C9D"))

        # Treeview Frame
        table_frame = Frame(self.root, bg="white", bd=2, relief="ridge", padx=10, pady=10)
        table_frame.pack(pady=10, fill="both", expand=True, padx=20)

        Label(table_frame, text="🛏️ Bed Status", font=("Arial", 12, "bold"), bg="white", fg="#227C9D").pack(anchor="w")

        columns = ("Bed No", "Patient Name", "Age", "Disease", "Status")
        self.tree = Treeview(table_frame, columns=columns, show="headings", height=15)
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=140, anchor="center")
        self.tree.pack(fill="both", expand=True)

    # ================= Load Data =================
    def load_bed_status(self):
        try:
            self.cursor.execute("SELECT bed_no, patient_name, age, disease, status FROM beds ORDER BY bed_no")
            rows = self.cursor.fetchall()
        except:
            rows = []

        self.tree.delete(*self.tree.get_children())
        for row in rows:
            self.tree.insert("", "end", values=row)

    def load_available_beds(self):
        try:
            self.cursor.execute("""
                SELECT bed_no FROM beds 
                WHERE LOWER(TRIM(status)) IN ('', 'empty', 'available') OR status IS NULL
                ORDER BY bed_no
            """)
            beds = [row[0] for row in self.cursor.fetchall()]
        except:
            beds = []

        if beds:
            self.bed_box['values'] = beds
            self.bed_box.current(0)
        else:
            self.bed_box['values'] = ["No beds available"]
            self.bed_box.current(0)

    # ================= Fetch Patient =================
    def fetch_patient(self):
        name = self.name_entry.get().strip()
        if not name:
            messagebox.showwarning("⚠ Warning", "Enter patient name to fetch")
            return
        try:
            self.cursor.execute("SELECT age, problem FROM patients WHERE name=%s ORDER BY created_at DESC LIMIT 1", (name,))
            result = self.cursor.fetchone()
            if result:
                age, disease = result
                self.age_entry.delete(0, END)
                self.age_entry.insert(0, age)
                self.disease_entry.delete(0, END)
                self.disease_entry.insert(0, disease)
                messagebox.showinfo("Info", f"Patient details fetched for {name}")
            else:
                messagebox.showinfo("Info", "No previous record found")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    # ================= Admit Patient =================
    def admit_patient(self):
        bed = self.bed_box.get()
        name = self.name_entry.get().strip()
        age = self.age_entry.get().strip()
        disease = self.disease_entry.get().strip()
        today = date.today().strftime("%Y-%m-%d")

        if not all([bed, name, age, disease]):
            messagebox.showwarning("⚠ Warning", "Please fill all fields")
            return
        if bed == "No beds available":
            messagebox.showwarning("⚠ Warning", "No beds available for admission")
            return

        try:
            # Update bed
            self.cursor.execute("""
                UPDATE beds SET patient_name=%s, age=%s, disease=%s, status='Occupied'
                WHERE bed_no=%s
            """, (name, age, disease, bed))
            self.db.commit()

            # Get patient_id from patients table
            self.cursor.execute("SELECT patient_id FROM patients WHERE name=%s AND age=%s ORDER BY patient_id DESC LIMIT 1", (name, age))
            result = self.cursor.fetchone()
            if result:
                patient_id = result[0]
            else:
                # Insert new patient if not exists
                self.cursor.execute("""
                    INSERT INTO patients (name, age, created_at)
                    VALUES (%s, %s, NOW())
                """, (name, age))
                self.db.commit()
                self.cursor.execute("SELECT LAST_INSERT_ID()")
                patient_id = self.cursor.fetchone()[0]

            # Insert into patient_admitted
            self.cursor.execute("""
                INSERT INTO patient_admitted (patient_id, bed_no, admitted_at)
                VALUES (%s, %s, NOW())
            """, (patient_id, bed))
            self.db.commit()

            messagebox.showinfo("Admit", f"Patient admitted to Bed {bed}")
            self.load_bed_status()
            self.load_available_beds()

        except Exception as e:
            messagebox.showerror("Error", str(e))

    # ================= Auto Refresh =================
    def auto_refresh(self):
        self.load_bed_status()
        self.load_available_beds()
        self.root.after(1000, self.auto_refresh)


if __name__ == "__main__":
    ReceptionistBedView()
