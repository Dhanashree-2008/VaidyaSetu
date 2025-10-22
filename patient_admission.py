import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
from datetime import date, datetime
from DBconnect import DBConnection


class PatientAdmissionApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Divekar Hospital - Patient Admission")
        self.root.geometry("1200x780")
        self.root.configure(bg="#f9fafb")

        # Database connection
        self.db = DBConnection("localhost", "root", "Dhanu@6790", "hospital")
        self.cursor = self.db.get_cursor()

        self.create_header()
        self.create_form()
        self.create_beds_table()
        self.load_beds_data()
        self.auto_refresh()

        self.root.mainloop()

    # ================= HEADER =================
    def create_header(self):
        header = tk.Frame(self.root, bg="#227C9D", height=70)
        header.pack(fill="x")

        try:
            logo_img = Image.open("Divekar_Hospital_Logo.png").resize((50, 50))
            self.logo_photo = ImageTk.PhotoImage(logo_img)
            tk.Label(header, image=self.logo_photo, bg="#227C9D").place(x=20, y=10)
        except:
            pass

        tk.Label(header, text="🏥  Patient Admission",
                 font=("Segoe UI", 22, "bold"), fg="white", bg="#227C9D").place(relx=0.5, rely=0.5, anchor="center")

    # ================= FORM =================
    def create_form(self):
        self.form = tk.Frame(self.root, bg="white", bd=0, highlightbackground="#e5e7eb", highlightthickness=2)
        self.form.pack(pady=20, padx=30, fill="x")

        title = tk.Label(self.form, text="🩺 Patient Registration & Bed Admission",
                         fg="#227C9D", bg="white", font=("Segoe UI", 18, "bold"))
        title.grid(row=0, column=0, columnspan=4, pady=15)

        # Left Column
        self.name_entry = self.add_label_entry("👤 Name", 1, 0)
        self.contact_entry = self.add_label_entry("📱 Contact", 2, 0)
        self.age_entry = self.add_label_entry("🎂 Age", 3, 0)
        self.blood_entry = self.add_label_entry("🩸 Blood Group", 4, 0)

        # Right Column
        self.address_entry = self.add_label_entry("🏠 Address", 1, 2)
        self.gender_entry = self.add_label_entry("⚧ Gender", 2, 2)
        self.dob_entry = self.add_label_entry("📅 DOB (YYYY-MM-DD)", 3, 2)
        self.problem_entry = self.add_label_entry("💉 Problem", 4, 2)

        # Doctor Name Dropdown
        tk.Label(self.form, text="👨‍⚕️ Doctor Name", font=("Segoe UI", 12), bg="white").grid(row=5, column=0, sticky="w", pady=5)
        self.doctor_box = ttk.Combobox(self.form, values=["Namita", "Girish"], state="readonly", width=30, font=("Segoe UI", 11))
        self.doctor_box.grid(row=5, column=1, pady=5, padx=10)
        self.doctor_box.current(0)

        # Bed Selection Row
        tk.Label(self.form, text="🛏️ Select Bed No", font=("Segoe UI", 12), bg="white").grid(row=5, column=2, sticky="w", pady=5)
        self.bed_box = ttk.Combobox(self.form, values=[], state="readonly", width=30, font=("Segoe UI", 11))
        self.bed_box.grid(row=5, column=3, pady=5, padx=10)

        # Token generation
        tk.Button(self.form, text="🎟 Generate Token", bg="#227C9D", fg="white",
                  font=("Segoe UI", 11, "bold"), relief="flat", activebackground="#12526b",
                  cursor="hand2", command=self.generate_token).grid(row=6, column=0, pady=10)

        self.token_entry = tk.Entry(self.form, font=("Segoe UI", 11), width=32, relief="solid", bd=1, state="readonly")
        self.token_entry.grid(row=6, column=1, pady=10, padx=10)

        # Submit / Reset / Fetch Buttons
        btn_frame = tk.Frame(self.form, bg="white")
        btn_frame.grid(row=7, column=0, columnspan=4, pady=15)

        submit_btn = tk.Button(btn_frame, text="💾 Submit", bg="#f59e0b", fg="white",
                               font=("Segoe UI", 11, "bold"), relief="flat",
                               activebackground="#d97706", cursor="hand2",
                               command=self.submit_patient)
        submit_btn.pack(side="left", padx=10)

        reset_btn = tk.Button(btn_frame, text="🔄 Reset", bg="#f59e0b", fg="white",
                              font=("Segoe UI", 11, "bold"), relief="flat",
                              activebackground="#d97706", cursor="hand2",
                              command=self.reset_form)
        reset_btn.pack(side="left", padx=10)

        fetch_btn = tk.Button(btn_frame, text="🔍 Fetch Patient", bg="#227C9D", fg="white",
                              font=("Segoe UI", 11, "bold"), relief="flat", activebackground="#12526b",
                              cursor="hand2", command=self.fetch_patient)
        fetch_btn.pack(side="left", padx=10)

        # Hover effect
        for btn in [submit_btn, reset_btn, fetch_btn]:
            btn.bind("<Enter>", lambda e, b=btn: b.config(bg="#fbbf24") if b != fetch_btn else b.config(bg="#12526b"))
            btn.bind("<Leave>", lambda e, b=btn: b.config(bg="#f59e0b") if b != fetch_btn else b.config(bg="#227C9D"))

        for i in range(4):
            self.form.grid_columnconfigure(i, weight=1)

    def add_label_entry(self, text, row, col):
        tk.Label(self.form, text=text, font=("Segoe UI", 12), bg="white").grid(row=row, column=col, sticky="w", pady=5, padx=10)
        e = tk.Entry(self.form, font=("Segoe UI", 11), width=30, relief="solid", bd=1)
        e.grid(row=row, column=col + 1, pady=5, padx=10)
        return e

    # ================= BEDS TABLE =================
    def create_beds_table(self):
        frame = tk.Frame(self.root, bg="white", bd=0, highlightbackground="#e5e7eb", highlightthickness=2)
        frame.pack(pady=10, padx=30, fill="both", expand=True)

        tk.Label(frame, text="🛏️ Current Bed Availability",
                 font=("Segoe UI", 15, "bold"), fg="#227C9D", bg="white").pack(anchor="w", pady=5, padx=10)

        cols = ("Bed No", "Patient", "Age", "Disease", "Status")
        self.tree = ttk.Treeview(frame, columns=cols, show="headings", height=12)
        for col in cols:
            self.tree.heading(col, text=col)
            self.tree.column(col, anchor="center", width=200)
        self.tree.pack(fill="both", expand=True, padx=10, pady=10)

        style = ttk.Style()
        style.configure("Treeview", font=("Segoe UI", 10), rowheight=30,
                        background="#ffffff", fieldbackground="#ffffff")
        style.configure("Treeview.Heading", font=("Segoe UI", 11, "bold"),
                        background="#227C9D", foreground="white")

    # ================= LOAD BED DATA =================
    def load_beds_data(self):
        if self.cursor:
            self.cursor.execute("""
                SELECT bed_no, patient_name, age, disease, status
                FROM beds
                ORDER BY bed_no
            """)
            all_rows = self.cursor.fetchall()
            available_beds = [r[0] for r in all_rows if r[4] in ("Available", "Empty", None, "", " ")]
        else:
            all_rows, available_beds = [], []

        self.tree.delete(*self.tree.get_children())
        for row in all_rows:
            self.tree.insert("", "end", values=row)

        self.bed_box["values"] = available_beds
        if available_beds:
            self.bed_box.current(0)

    def auto_refresh(self):
        self.load_beds_data()
        self.root.after(2000, self.auto_refresh)

    # ================= TOKEN =================
    def generate_token(self):
        today = date.today().strftime("%Y-%m-%d")
        self.cursor.execute("SELECT IFNULL(MAX(token_no),0)+1 FROM appointments WHERE appt_date=%s", (today,))
        token = self.cursor.fetchone()[0]
        self.token_entry.config(state="normal")
        self.token_entry.delete(0, tk.END)
        self.token_entry.insert(0, str(token))
        self.token_entry.config(state="readonly")

    # ================= FETCH PATIENT =================
    def fetch_patient(self):
        contact = self.contact_entry.get().strip()
        if not contact:
            messagebox.showwarning("⚠ Warning", "Enter contact number to fetch patient")
            return

        try:
            self.cursor.execute("SELECT * FROM patients WHERE contact=%s ORDER BY created_at DESC LIMIT 1", (contact,))
            patient = self.cursor.fetchone()
            if patient:
                _, name, contact, age, blood, address, gender, dob, problem, _ = patient
                self.name_entry.delete(0, tk.END)
                self.name_entry.insert(0, name)
                self.contact_entry.delete(0, tk.END)
                self.contact_entry.insert(0, contact)
                self.age_entry.delete(0, tk.END)
                self.age_entry.insert(0, age)
                self.blood_entry.delete(0, tk.END)
                self.blood_entry.insert(0, blood)
                self.address_entry.delete(0, tk.END)
                self.address_entry.insert(0, address)
                self.gender_entry.delete(0, tk.END)
                self.gender_entry.insert(0, gender)
                self.dob_entry.delete(0, tk.END)
                self.dob_entry.insert(0, dob)
                self.problem_entry.delete(0, tk.END)
                self.problem_entry.insert(0, problem)
                messagebox.showinfo("ℹ Info", "Patient details fetched successfully")
            else:
                messagebox.showinfo("ℹ Info", "No patient found with this contact")
        except Exception as e:
            messagebox.showerror("❌ Error", str(e))

    # ================= SUBMIT =================
    def submit_patient(self):
        name = self.name_entry.get()
        contact = self.contact_entry.get()
        age = self.age_entry.get()
        blood = self.blood_entry.get()
        address = self.address_entry.get()
        gender = self.gender_entry.get()
        dob = self.dob_entry.get()
        problem = self.problem_entry.get()
        doctor_name = self.doctor_box.get()
        bed_no = self.bed_box.get()
        token_no = self.token_entry.get()

        if not all([name, contact, age, blood, address, gender, dob, problem, bed_no, token_no, doctor_name]):
            messagebox.showwarning("⚠ Warning", "Please fill all fields & select a bed and doctor")
            return

        try:
            # Check if patient exists
            self.cursor.execute("SELECT patient_id FROM patients WHERE contact=%s ORDER BY created_at DESC LIMIT 1", (contact,))
            result = self.cursor.fetchone()
            if result:
                patient_id = result[0]
            else:
                # Insert new patient
                self.cursor.execute("""
                    INSERT INTO patients 
                    (name, contact, age, blood_group, address, gender, dob, problem, created_at)
                    VALUES (%s,%s,%s,%s,%s,%s,%s,%s,NOW())
                """, (name, contact, age, blood, address, gender, dob, problem))
                self.db.commit()
                self.cursor.execute("SELECT LAST_INSERT_ID()")
                patient_id = self.cursor.fetchone()[0]

            # Appointment
            today = date.today().strftime("%Y-%m-%d")
            appt_time = datetime.now().strftime("%H:%M:%S")
            self.cursor.execute("""
                INSERT INTO appointments 
                (patient_id, doctor_name, appt_date, appt_time, token_no, problem, status)
                VALUES (%s,%s,%s,%s,%s,%s,'Pending')
            """, (patient_id, doctor_name, today, appt_time, token_no, problem))
            self.db.commit()

            # Update bed
            self.cursor.execute("""
                UPDATE beds 
                SET patient_name=%s, age=%s, disease=%s, status='Occupied'
                WHERE bed_no=%s
            """, (name, age, problem, bed_no))
            self.db.commit()

            # Insert into patient_admitted
            self.cursor.execute("""
                INSERT INTO patient_admitted 
                (patient_id, bed_no, token_no, admitted_at)
                VALUES (%s,%s,%s,NOW())
            """, (patient_id, bed_no, token_no))
            self.db.commit()

            messagebox.showinfo("✅ Success", f"Patient admitted!\nDoctor: {doctor_name}\nToken: {token_no}, Bed: {bed_no}")
            self.reset_form()
            self.load_beds_data()

        except Exception as e:
            messagebox.showerror("❌ Error", str(e))

    # ================= RESET =================
    def reset_form(self):
        for entry in [self.name_entry, self.contact_entry, self.age_entry, self.blood_entry,
                      self.address_entry, self.gender_entry, self.dob_entry, self.problem_entry]:
            entry.delete(0, tk.END)
        self.bed_box.set("")
        self.doctor_box.set("Namita")
        self.token_entry.config(state="normal")
        self.token_entry.delete(0, tk.END)
        self.token_entry.config(state="readonly")
'''

# === RUN ===
if __name__ == "__main__":
    PatientAdmissionApp()
'''