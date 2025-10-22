from tkinter import *
from tkinter import ttk, FLAT, messagebox
import datetime
from PIL import Image, ImageTk
import os
from DBconnect import DBConnection
from beds3 import ReceptionistBedView
from receptionistappointment import AppointmentsDashboard
from bill import BillingForm
from search_patients import Search_Patients
from patient_admission import PatientAdmissionApp
from Patient_entry import Patient_Appointment
from patient_admitted import PatientAdmittedUI
from activity_log import ActivityLogUI
from staff_shifts import ShiftManagement
from patient_history import PatientHistory
from analytics import HospitalDashboard


class ReceptionistDashboard(Tk):
    def __init__(self, username=None):
        super().__init__()
        self.title("Receptionist Dashboard | Divekar Hospital")
        self.geometry("1366x768")
        self.configure(bg="#f4f6f9")
        self.username = username
        self.after_id = None
        self.logo_tk = None  # Keep logo reference alive

        # === COLORS ===
        self.colors = {
            "primary": "#227C9D",
            "secondary": "#17C3B2",
            "accent": "#FFCB77",
            "danger": "#FE6D73",
            "success": "#06D6A0",
            "warning": "#FF9F1C",
            "light": "#FEF9EF",
            "dark": "#1D3557"
        }

        # === BUILD UI ===
        self.create_sidebar()
        self.create_header()
        self.create_main_area()
        self.update_time()
        self.load_real_stats()

    # ---------------- Sidebar ----------------
    def create_sidebar(self):
        sidebar = Frame(self, bg=self.colors["primary"], width=220)
        sidebar.pack(side="left", fill="y")

        try:
            current_dir = os.path.dirname(os.path.abspath(__file__))
            logo_path = os.path.join(current_dir, "Images", "FINAL_LOGO.png")
            if not os.path.exists(logo_path):
                raise FileNotFoundError(f"Logo not found at {logo_path}")

            logo_img = Image.open(logo_path).resize((100, 100), Image.ANTIALIAS)
            self.logo_tk = ImageTk.PhotoImage(logo_img)
            logo_label = Label(sidebar, image=self.logo_tk, bg=self.colors["primary"])
            logo_label.image = self.logo_tk
            logo_label.pack(pady=10)
        except Exception as e:
            print("Logo Load Error:", e)
            Label(sidebar, text="🏥", font=("Arial", 24), bg=self.colors["primary"], fg="white").pack(pady=10)

        Label(sidebar, text=f"Welcome, {self.username or 'Receptionist'}",
              bg=self.colors["primary"], fg="white", font=("Arial", 10, "bold"), wraplength=200).pack(pady=5)

        # Sidebar Buttons
        buttons = [
            ("📊 Dashboard Overview", self.show_dashboard),
            ("📅 Manage Appointments", self.open_appointments),
            ("🔍 Search Patients", self.open_search_patient),
            ("🔍 Patients_history", self.open_patients),
            ("➕ New Patient Entry", self.open_add_patient),
            ("🛏️ Bed Management", self.open_beds),
            ("➕ Staff_Shifts", self.open_shifts),
            ("🏥 Admitted Patients", self.open_admitted_patients),
            ("📝 Activity Log", self.open_activity_log),
            ("📈 Analytics", self.open_analytics),
            ("🚪 Logout", self.logout)
        ]

        for text, cmd in buttons:
            btn = Button(sidebar, text=text, bg=self.colors["primary"], fg="white",
                         font=("Arial", 11), relief=FLAT, padx=10, pady=12,
                         command=cmd, anchor="w")
            btn.pack(fill="x", pady=2, padx=5)
            btn.bind("<Enter>", lambda e, b=btn: b.config(bg=self.colors["dark"]))
            btn.bind("<Leave>", lambda e, b=btn: b.config(bg=self.colors["primary"]))

    # ---------------- Header ----------------
    def create_header(self):
        header = Frame(self, bg="white", height=80)
        header.pack(fill="x")

        Label(header, text="Receptionist Dashboard",
              bg="white", fg=self.colors["primary"], font=("Arial", 18, "bold")).pack(side="left", padx=20, pady=20)

        time_frame = Frame(header, bg="white")
        time_frame.pack(side="right", padx=20)
        self.date_label = Label(time_frame, text="", bg="white", fg=self.colors["dark"], font=("Arial", 10))
        self.date_label.pack(anchor="e")
        self.time_label = Label(time_frame, text="", bg="white", fg=self.colors["primary"], font=("Arial", 12, "bold"))
        self.time_label.pack(anchor="e")

        Button(header, text="👤", font=("Arial", 14), bg="white", relief=FLAT, fg=self.colors["primary"]).pack(side="right", padx=10)

    # ---------------- Clock ----------------
    def update_time(self):
        now = datetime.datetime.now()
        self.time_label.config(text=now.strftime("%H:%M:%S"))
        self.date_label.config(text=now.strftime("%A, %d %B %Y"))
        self.after_id = self.after(1000, self.update_time)

    # ---------------- Main Area ----------------
    def create_main_area(self):
        self.main = Frame(self, bg="#f4f6f9")
        self.main.pack(fill="both", expand=True, padx=20, pady=20)

        # Welcome Frame
        welcome_frame = Frame(self.main, bg="white", bd=1, relief="solid", padx=20, pady=15)
        welcome_frame.pack(fill="x", pady=(0, 20))
        Label(welcome_frame, text="Welcome to Vaidya Setu",
              font=("Arial", 16, "bold"), bg="white", fg=self.colors["primary"]).pack(anchor="w")
        Label(welcome_frame, text="Streamline patient management and hospital operations",
              font=("Arial", 11), bg="white", fg=self.colors["dark"]).pack(anchor="w")

        # Stats Cards
        stats_frame = Frame(self.main, bg="#f4f6f9")
        stats_frame.pack(fill="x", pady=(0, 20))
        self.stats_data = {
            "Total Patients": {"value": "0", "color": self.colors["primary"], "icon": "👥"},
            "Today Appointments": {"value": "0", "color": self.colors["success"], "icon": "📅"},
            "Occupied Beds": {"value": "0", "color": self.colors["warning"], "icon": "🛏️"},
            "Available Beds": {"value": "0", "color": self.colors["secondary"], "icon": "✅"}
        }
        self.stat_cards = {}
        for key, data in self.stats_data.items():
            card = self.create_stat_card(stats_frame, key, data["value"], data["color"], data["icon"])
            card.pack(side="left", expand=True, fill="both", padx=5)
            self.stat_cards[key] = card

        # Quick Actions
        self.create_quick_actions()

        # Recent Activity
        self.create_recent_activity()

    def create_stat_card(self, parent, title, value, color, icon):
        frame = Frame(parent, bg=color, relief="raised", bd=1, padx=15, pady=15)
        title_frame = Frame(frame, bg=color)
        title_frame.pack(fill="x")
        Label(title_frame, text=icon, bg=color, fg="white", font=("Arial", 14)).pack(side="left")
        Label(title_frame, text=title, bg=color, fg="white", font=("Arial", 10)).pack(side="left", padx=5)
        Label(frame, text=value, bg=color, fg="white", font=("Arial", 20, "bold")).pack(pady=5)
        return frame

    def darken_color(self, color):
        if color.startswith('#'):
            color = color[1:]
        r = max(0, int(color[0:2], 16)-20)
        g = max(0, int(color[2:4], 16)-20)
        b = max(0, int(color[4:6], 16)-20)
        return f"#{r:02x}{g:02x}{b:02x}"

    # ---------------- Quick Actions ----------------
    def create_quick_actions(self):
        actions_frame = Frame(self.main, bg="white", bd=1, relief="solid", padx=15, pady=15)
        actions_frame.pack(fill="x", pady=(0, 20))
        Label(actions_frame, text="🚀 Quick Actions", font=("Arial", 14, "bold"), bg="white").pack(anchor="w")
        actions_btn_frame = Frame(actions_frame, bg="white")
        actions_btn_frame.pack(fill="x", pady=10)

        quick_actions = [
            ("📅 Appointment Booking", self.open_appointment_booking, self.colors["success"]),
            ("🛏️ Bed Management", self.open_beds, self.colors["primary"]),
            ("💰 Generate Bill", self.open_billing, self.colors["warning"]),
            ("🔍 Find Patient", self.open_search_patient, self.colors["secondary"])
        ]

        for text, cmd, color in quick_actions:
            btn = Button(actions_btn_frame, text=text, bg=color, fg="white", font=("Arial", 10, "bold"),
                         relief="flat", padx=15, pady=10, command=cmd)
            btn.pack(side="left", padx=5, expand=True, fill="x")
            btn.bind("<Enter>", lambda e, b=btn: b.config(bg=self.darken_color(b.cget("bg"))))
            btn.bind("<Leave>", lambda e, b=btn, c=color: b.config(bg=c))

    # ---------------- Recent Activity ----------------
    def create_recent_activity(self):
        activity_frame = Frame(self.main, bg="white", bd=1, relief="solid", padx=15, pady=15)
        activity_frame.pack(fill="both", expand=True)
        Label(activity_frame, text="📈 Recent Activity", font=("Arial", 14, "bold"), bg="white").pack(anchor="w")
        notebook = ttk.Notebook(activity_frame)
        notebook.pack(fill="both", expand=True, pady=10)

        # Appointments tab
        appointments_tab = Frame(notebook, bg="white")
        notebook.add(appointments_tab, text="Today's Appointments")
        columns = ("Patient", "Doctor", "Time", "Status")
        self.appointments_tree = ttk.Treeview(appointments_tab, columns=columns, show="headings", height=8)
        for col in columns:
            self.appointments_tree.heading(col, text=col)
            self.appointments_tree.column(col, width=150, anchor="center")
        self.appointments_tree.pack(fill="both", expand=True, side="left", padx=5)
        scrollbar = ttk.Scrollbar(appointments_tab, orient="vertical", command=self.appointments_tree.yview)
        self.appointments_tree.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")

        # Beds tab
        beds_tab = Frame(notebook, bg="white")
        notebook.add(beds_tab, text="Bed Status")
        bed_columns = ("Bed No", "Patient", "Status", "Disease")
        self.beds_tree = ttk.Treeview(beds_tab, columns=bed_columns, show="headings", height=8)
        for col in bed_columns:
            self.beds_tree.heading(col, text=col)
            self.beds_tree.column(col, width=120, anchor="center")
        self.beds_tree.pack(fill="both", expand=True, side="left", padx=5)
        bed_scrollbar = ttk.Scrollbar(beds_tab, orient="vertical", command=self.beds_tree.yview)
        self.beds_tree.configure(yscrollcommand=bed_scrollbar.set)
        bed_scrollbar.pack(side="right", fill="y")

    # ---------------- Load Stats ----------------
    def load_real_stats(self):
        try:
            db = DBConnection("localhost", "root", "Dhanu@6790", "hospital")
            cursor = db.get_cursor()

            cursor.execute("SELECT COUNT(*) FROM patients")
            total_patients = cursor.fetchone()[0]

            cursor.execute("SELECT COUNT(*) FROM appointments WHERE DATE(appt_date) = CURDATE()")
            today_appointments = cursor.fetchone()[0]

            cursor.execute("SELECT COUNT(*) FROM beds WHERE LOWER(status) LIKE '%occupied%'")
            occupied_beds = cursor.fetchone()[0]

            cursor.execute("SELECT COUNT(*) FROM beds WHERE LOWER(status) IN ('available','empty','') OR status IS NULL")
            available_beds = cursor.fetchone()[0]

            self.update_stat_card("Total Patients", str(total_patients))
            self.update_stat_card("Today Appointments", str(today_appointments))
            self.update_stat_card("Occupied Beds", str(occupied_beds))
            self.update_stat_card("Available Beds", str(available_beds))

            # Load tables too
            self.load_appointments_table()
            self.load_beds_table()

        except Exception as e:
            print("Error loading stats:", e)

    def update_stat_card(self, title, value):
        if title in self.stat_cards:
            for widget in self.stat_cards[title].winfo_children():
                if isinstance(widget, Label) and "20" in widget.cget("font"):
                    widget.config(text=value)
                    break

    # ---------------- Load Table Data ----------------
    def load_appointments_table(self):
        """Load today's appointments"""
        try:
            db = DBConnection("localhost", "root", "Dhanu@6790", "hospital")
            cursor = db.get_cursor()

            query = """
                SELECT p.name, a.doctor_name, a.appt_time, a.status
                FROM appointments a
                JOIN patients p ON a.patient_id = p.patient_id
                WHERE DATE(a.appt_date) = CURDATE()
                ORDER BY a.appt_time ASC
            """
            cursor.execute(query)
            rows = cursor.fetchall()

            self.appointments_tree.delete(*self.appointments_tree.get_children())
            for row in rows:
                self.appointments_tree.insert("", "end", values=row)
        except Exception as e:
            print("Error loading appointments:", e)

    def load_beds_table(self):
        """Load bed status"""
        try:
            db = DBConnection("localhost", "root", "Dhanu@6790", "hospital")
            cursor = db.get_cursor()

            query = "SELECT bed_no, patient_name, status, disease FROM beds ORDER BY bed_no ASC"
            cursor.execute(query)
            rows = cursor.fetchall()

            self.beds_tree.delete(*self.beds_tree.get_children())
            for row in rows:
                self.beds_tree.insert("", "end", values=row)
        except Exception as e:
            print("Error loading beds:", e)

    # ---------------- Navigation ----------------
    def show_dashboard(self):
        self.load_real_stats()

    def open_appointments(self):
        AppointmentsDashboard()

    def open_patients(self):
        PatientHistory(self)

    def open_beds(self):
        ReceptionistBedView()

    def open_billing(self):
        BillingForm().billing_gui()

    def open_shifts(self):
        ShiftManagement(self)

    def open_search_patient(self):
        Search_Patients(self)

    def open_add_patient(self):
        PatientAdmissionApp()

    def open_admitted_patients(self):
        PatientAdmittedUI()

    def open_activity_log(self):
        ActivityLogUI()

    def open_analytics(self):
        import sys
        from PyQt5.QtWidgets import QApplication
        app = QApplication.instance()
        if not app:
            app = QApplication(sys.argv)
        dashboard = HospitalDashboard()
        dashboard.show()
        app.exec_()

    def open_appointment_booking(self):
        Patient_Appointment()

    # ---------------- Logout ----------------
    def logout(self):
        try:
            db = DBConnection("localhost", "root", "Dhanu@6790", "hospital")
            cursor = db.get_cursor()
            update_query = """
                UPDATE activity_log
                SET logout_at = NOW()
                WHERE username = %s AND role = 'Receptionist'
                ORDER BY id DESC
                LIMIT 1
            """
            cursor.execute(update_query, (self.username,))
            db.commit()
            messagebox.showinfo("Logout", "Logout Successful!")
            print(f"Logout time updated for {self.username}")
        except Exception as e:
            messagebox.showerror("Error", f"Error updating logout time:\n{e}")
        finally:
            from receptionistlogin import Login_Page
            self.destroy()
            Login_Page(self)
