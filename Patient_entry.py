import tkinter as tk
from tkinter import messagebox, ttk
from PIL import Image, ImageTk
from DBconnect import DBConnection
from datetime import datetime

class Patient_Appointment:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Divekar Hospital - Patient & Appointment Entry")
        self.root.geometry("900x950")
        self.root.configure(bg="#f0f2f5")

        # Database
        self.db = DBConnection("localhost", "root", "Dhanu@6790", "hospital")
        self.cursor = self.db.get_cursor()

        self.header_frame()
        self.center_frame()

        self.root.mainloop()

    # ====== Header ======
    def header_frame(self):
        header = tk.Frame(self.root, bg="#227C9D", height=60)
        header.pack(fill="x")
        tk.Label(header, text="Appointment & Patient Entry", font=("Helvetica", 22, "bold"),
                 fg="white", bg="#227C9D").place(relx=0.5, rely=0.5, anchor="center")
        tk.Frame(self.root, bg="#e68a3f", height=4).pack(fill="x")

    # ====== Center Form ======
    def center_frame(self):
        container = tk.Frame(self.root, bg="#f0f2f5")
        container.pack(expand=True, fill='both')

        self.form_frame = tk.Frame(container, bg="white", bd=2, padx=30, pady=30, relief=tk.RIDGE)
        self.form_frame.place(relx=0.5, rely=0.5, anchor="center")

        tk.Label(self.form_frame, text="Patient Registration & Appointment", fg="#227C9D", bg="white",
                 font=("Arial", 20, "bold")).grid(row=0, column=0, columnspan=3, pady=10)

        # Patient fields
        patient_labels = [
            "👤 Patient Name", "📱 Contact Number", "👶 Age", "🩸 Blood Group",
            "🏠 Address", "♀ Gender", "📅 Date of Birth", "🩺 Problem"
        ]

        self.entries = []

        for i, label in enumerate(patient_labels):
            tk.Label(self.form_frame, text=label, bg="white", font=("Arial", 12)).grid(row=i+1, column=0, padx=10, pady=5, sticky='w')
            entry = tk.Entry(self.form_frame, font=("Arial", 12), width=38, relief=tk.FLAT,
                             highlightthickness=2, highlightbackground="#ccc", highlightcolor="#227C9D")
            entry.grid(row=i+1, column=1, padx=10, pady=5)
            self.entries.append(entry)

        # Fetch patient button
        fetch_btn = tk.Button(self.form_frame, text="Fetch Patient", bg="#2a9d8f", fg="white",
                              font=("Arial", 11, "bold"), width=15, command=self.fetch_patient)
        fetch_btn.grid(row=1, column=2, padx=10, pady=5)

        # Doctor dropdown
        tk.Label(self.form_frame, text="🩺 Select Doctor", bg="white", font=("Arial", 12)).grid(row=len(patient_labels)+1, column=0, padx=10, pady=5, sticky='w')
        doctors = ["Namita", "Girish"]
        self.doctor_combobox = ttk.Combobox(self.form_frame, values=doctors, font=("Arial", 12), width=36, state="readonly")
        self.doctor_combobox.grid(row=len(patient_labels)+1, column=1, padx=10, pady=5)
        self.doctor_combobox.current(0)

        # Appointment date
        tk.Label(self.form_frame, text="📅 Appointment Date (YYYY-MM-DD)", bg="white", font=("Arial", 12)).grid(row=len(patient_labels)+2, column=0, padx=10, pady=5, sticky='w')
        self.appt_date_entry = tk.Entry(self.form_frame, font=("Arial", 12), width=38, relief=tk.FLAT,
                                        highlightthickness=2, highlightbackground="#ccc", highlightcolor="#227C9D")
        self.appt_date_entry.grid(row=len(patient_labels)+2, column=1, padx=10, pady=5)

        # Token generation
        tk.Button(self.form_frame, text="Generate Token", bg="#227C9D", fg="white", font=("Arial", 12), width=20,
                  activebackground="#1e5e7e", activeforeground="white", command=self.generate_token).grid(row=len(patient_labels)+3, column=0, pady=10)
        self.token_entry = tk.Entry(self.form_frame, font=("Arial", 12), width=38, relief=tk.FLAT,
                                    highlightthickness=2, highlightbackground="#ccc", highlightcolor="#227C9D", state="readonly")
        self.token_entry.grid(row=len(patient_labels)+3, column=1, padx=10, pady=10)

        # Submit and Reset buttons
        submit_btn = tk.Button(self.form_frame, text="Submit", bg="#e68a3f", fg="white", font=("Arial", 12), width=20,
                               activebackground="#d97706", activeforeground="white", command=self.submit_patient_appointment)
        submit_btn.grid(row=len(patient_labels)+4, column=0, pady=20)
        reset_btn = tk.Button(self.form_frame, text="Reset", bg="#e68a3f", fg="white", font=("Arial", 12), width=20,
                              activebackground="#d97706", activeforeground="white", command=self.reset_form)
        reset_btn.grid(row=len(patient_labels)+4, column=1, pady=20)

        for btn in [submit_btn, reset_btn, fetch_btn]:
            btn.bind("<Enter>", lambda e, b=btn: b.config(bg="#d97706" if b != fetch_btn else "#218838"))
            btn.bind("<Leave>", lambda e, b=btn: b.config(bg="#e68a3f" if b != fetch_btn else "#2a9d8f"))

    # ====== Fetch existing patient ======
    def fetch_patient(self):
        name = self.entries[0].get().strip()
        if not name:
            messagebox.showwarning("Warning", "Please enter patient name")
            return
        try:
            self.cursor.execute("SELECT * FROM patients WHERE name=%s ORDER BY created_at DESC LIMIT 1", (name,))
            result = self.cursor.fetchone()
            if result:
                # autofill
                self.entries[1].delete(0, tk.END)
                self.entries[1].insert(0, result[2] or "")
                self.entries[2].delete(0, tk.END)
                self.entries[2].insert(0, result[3] or "")
                self.entries[3].delete(0, tk.END)
                self.entries[3].insert(0, result[4] or "")
                self.entries[4].delete(0, tk.END)
                self.entries[4].insert(0, result[5] or "")
                self.entries[5].delete(0, tk.END)
                self.entries[5].insert(0, result[6] or "")
                self.entries[6].delete(0, tk.END)
                self.entries[6].insert(0, result[7].strftime("%Y-%m-%d") if result[7] else "")
                self.entries[7].delete(0, tk.END)
                self.entries[7].insert(0, result[8] or "")
                messagebox.showinfo("Info", f"Patient '{name}' data loaded")
            else:
                messagebox.showinfo("Info", f"No patient named '{name}' found. You can add new.")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    # ====== Generate Token ======
    def generate_token(self):
        try:
            appt_date = self.appt_date_entry.get().strip()
            if not appt_date:
                messagebox.showwarning("Warning", "Please enter appointment date first")
                return
            try:
                datetime.strptime(appt_date, "%Y-%m-%d")
            except ValueError:
                messagebox.showerror("Error", "Invalid date format. Use YYYY-MM-DD.")
                return
            self.cursor.execute("SELECT IFNULL(MAX(token_no),0)+1 FROM appointments WHERE appt_date = %s", (appt_date,))
            token_no = self.cursor.fetchone()[0]

            self.token_entry.config(state="normal")
            self.token_entry.delete(0, tk.END)
            self.token_entry.insert(0, str(token_no))
            self.token_entry.config(state="readonly")
        except Exception as e:
            messagebox.showerror("Error", f"Token generation failed: {e}")

    # ====== Submit Patient & Appointment ======
    def submit_patient_appointment(self):
        try:
            patient_values = [entry.get() for entry in self.entries]
            token_no = self.token_entry.get()
            doctor_name = self.doctor_combobox.get()
            appt_date = self.appt_date_entry.get().strip()
            problem = self.entries[7].get()

            if not all(patient_values) or not token_no or not doctor_name or not appt_date:
                messagebox.showwarning("Warning", "Please fill all fields and generate token")
                return

            try:
                datetime.strptime(appt_date, "%Y-%m-%d")
            except ValueError:
                messagebox.showerror("Error", "Invalid date format. Use YYYY-MM-DD.")
                return

            # Insert patient if not already exists
            self.cursor.execute("SELECT patient_id FROM patients WHERE name=%s ORDER BY created_at DESC LIMIT 1", (patient_values[0],))
            result = self.cursor.fetchone()
            if result:
                patient_id = result[0]
            else:
                patient_query = """INSERT INTO patients 
                           (name, contact, age, blood_group, address, gender, dob, problem, created_at)
                           VALUES (%s,%s,%s,%s,%s,%s,%s,%s,NOW())"""
                self.cursor.execute(patient_query, tuple(patient_values))
                self.db.commit()
                self.cursor.execute("SELECT LAST_INSERT_ID()")
                patient_id = self.cursor.fetchone()[0]

            now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            appt_query = """INSERT INTO appointments
                            (patient_id, doctor_name, appt_date, token_no, problem, status, appt_time)
                            VALUES (%s, %s, %s, %s, %s, 'Pending', %s)"""
            self.cursor.execute(appt_query, (patient_id, doctor_name, appt_date, token_no, problem, now))
            self.db.commit()

            messagebox.showinfo("Success", f"Appointment confirmed.\nToken No: {token_no}\nDate: {appt_date}")
            self.reset_form()
        except Exception as e:
            messagebox.showerror("Error", f"Failed: {e}")

    # ====== Reset Form ======
    def reset_form(self):
        for entry in self.entries:
            entry.delete(0, tk.END)
        self.doctor_combobox.current(0)
        self.appt_date_entry.delete(0, tk.END)
        self.token_entry.config(state="normal")
        self.token_entry.delete(0, tk.END)
        self.token_entry.config(state="readonly")


if __name__ == "__main__":
    Patient_Appointment()
