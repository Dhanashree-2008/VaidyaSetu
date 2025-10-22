from tkinter import *
from tkinter.ttk import Treeview
from PIL import Image, ImageTk
import datetime
from DBconnect import DBConnection
from bedsallocated import DoctorBedView
from appointmentdash import AppointmentsDashboard
from search_patients import Search_Patients
from patient_admitted import PatientAdmittedUI
from activity_log import ActivityLogUI
from view_shifts import ViewShifts
from patient_history import PatientHistory
from analytics import HospitalDashboard


class DoctorDashboardUI:
    def __init__(self, username=None):
        self.root = Tk()
        self.root.title("Doctor Dashboard | Divekar Hospital")
        self.root.geometry("1440x900")
        self.root.configure(bg="#f0f2f5")
        self.username = username

        # DB connection
        self.db = DBConnection("localhost", "root", "Dhanu@6790", "hospital")
        self.cursor = self.db.get_cursor()

        # Record login
        self.activity_id = self.record_login()

        self.gui_design()
        self.update_time()
        self.load_data_from_db()
        self.update_notifications()

        self.root.mainloop()

    # ===== GUI DESIGN =====
    def gui_design(self):
        # Sidebar
        sidebar = Frame(self.root, bg="#227C9D", width=220)
        sidebar.pack(side="left", fill="y")
        sidebar.pack_propagate(False)

        # Logo
        try:
            logo_img = Image.open("./Images/FINAL_LOGO.png").resize((100, 100))
            self.logo_tk = ImageTk.PhotoImage(logo_img)
            Label(sidebar, image=self.logo_tk, bg="#227C9D").pack(pady=20)
        except:
            Label(sidebar, text="VAIDYA SETU", font=("Arial", 18, "bold"),
                  bg="#227C9D", fg="white").pack(pady=30)

        # Menu buttons
        menu_items = [
            ("Dashboard", None),
            ("Bed Status", self.open_beds),
            ("Appointments", self.open_appointments),
            ("Patients_history", self.open_patients),
            ("Search Patients", self.open_search_patients),
            ("Patient Admitted", self.open_patient_admitted),
            ("Analytics", self.open_analytics),
            ("View Shifts", self.open_view_shifts),
            ("Activity Log", self.open_activity_log),
            ("Logout", self.logout),
        ]

        for item, command in menu_items:
            btn = Button(sidebar, text=item, bg="#15525f", fg="white",
                         font=("Arial", 12, "bold"), relief=FLAT, padx=10, pady=10,
                         command=command if command else None)
            btn.pack(fill="x", pady=5, padx=10)
            self.add_hover_effect(btn, "#1a5f73", "#15525f")

        # Topbar
        topbar = Frame(self.root, bg="#f5f5f5", height=60)
        topbar.pack(side="top", fill="x")
        self.time_label = Label(topbar, text="", font=("Arial", 12), bg="#f5f5f5")
        self.time_label.pack(side="left", padx=20)
        Label(topbar, text=self.username, font=("Arial", 14, "bold"),
              bg="#f5f5f5").pack(side="left", padx=20)
        Button(topbar, text="\U0001F464", bg="#f5f5f5",
               font=("Arial", 14), relief=FLAT).pack(side="right", padx=20)

        # Main area
        main_area = Frame(self.root, bg="#f0f2f5")
        main_area.pack(side="left", fill="both", expand=True, padx=20, pady=10)

        # Stats cards
        stats_frame = Frame(main_area, bg="#f0f2f5")
        stats_frame.pack(fill="x", pady=10)
        stats = [
            ("Total Beds", "0", "#e68a3f"),
            ("Occupied Beds", "0", "#e63946"),
            ("Empty Beds", "0", "#2a9d8f"),
            ("Today Admissions", "0", "#f4a261")
        ]
        self.cards = {}
        for title, value, color in stats:
            card = Frame(stats_frame, bg=color, bd=0, relief="raised", padx=20, pady=20)
            card.pack(side="left", expand=True, padx=10, fill="both")
            Label(card, text=title, font=("Arial", 12, "bold"), bg=color, fg="white").pack(anchor="w")
            val_label = Label(card, text=value, font=("Arial", 20, "bold"), bg=color, fg="white")
            val_label.pack(anchor="w", pady=(10, 0))
            self.cards[title] = val_label

        # Notifications
        notif_frame = Frame(main_area, bg="white", bd=1, relief="solid", padx=10, pady=10)
        notif_frame.pack(fill="x", pady=10)
        Label(notif_frame, text="Notifications / Recent Activity",
              font=("Arial", 12, "bold"), bg="white").pack(anchor="w")
        self.notif_text = Text(notif_frame, height=5, bg="#f5f5f5", fg="#333333", wrap=WORD)
        self.notif_text.pack(fill="both", expand=True)

        # ===== Beds Table (without scrollbars) =====
        bed_frame = Frame(main_area, bg="white", bd=1, relief="solid", padx=10, pady=10)
        bed_frame.pack(fill="both", expand=True, pady=10)

        Label(bed_frame, text="🛏️ Beds Allocated (From beds Table)",
              font=("Georgia", 14, "bold"), bg="white").pack(pady=(0, 10))

        columns = ("Bed No", "Patient Name", "Age", "Disease", "Status")
        self.tree = Treeview(bed_frame, columns=columns, show="headings")

        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=150, anchor="center", stretch=True)

        self.tree.pack(fill="both", expand=True)

    # ===== Hover effect =====
    def add_hover_effect(self, widget, normal_color, hover_color):
        widget.bind("<Enter>", lambda e: widget.config(bg=hover_color))
        widget.bind("<Leave>", lambda e: widget.config(bg=normal_color))

    # ===== Clock =====
    def update_time(self):
        now = datetime.datetime.now().strftime("%d-%m-%Y %H:%M:%S")
        self.time_label.config(text=now)
        self.root.after(1000, self.update_time)
    def open_view_shifts(self):
        ViewShifts(self.root)

    # ===== Load dynamic data =====
    def load_data_from_db(self):
        try:
            # Beds Table
            self.cursor.execute("SELECT bed_no, patient_name, age, disease, status FROM beds ORDER BY bed_no")
            records = self.cursor.fetchall()
            self.tree.delete(*self.tree.get_children())
            for row in records:
                tag = "occupied" if str(row[4]).lower() == "occupied" else "empty"
                self.tree.insert("", "end", values=row, tags=(tag,))
            self.tree.tag_configure("occupied", background="#f8d7da")
            self.tree.tag_configure("empty", background="#d4edda")

            # Stats
            self.cursor.execute("SELECT COUNT(*) FROM beds")
            total_beds = self.cursor.fetchone()[0]
            self.cursor.execute("SELECT COUNT(*) FROM beds WHERE status='Occupied'")
            occupied = self.cursor.fetchone()[0]
            empty = total_beds - occupied
            self.cards["Total Beds"].config(text=str(total_beds))
            self.cards["Occupied Beds"].config(text=str(occupied))
            self.cards["Empty Beds"].config(text=str(empty))

            # Today Admissions
            today = datetime.date.today().strftime("%Y-%m-%d")
            self.cursor.execute("SELECT COUNT(*) FROM patient_admitted WHERE DATE(admitted_at)=%s", (today,))
            admissions = self.cursor.fetchone()[0]
            self.cards["Today Admissions"].config(text=str(admissions))

        except Exception as e:
            print("DB Error:", e)

        self.root.after(5000, self.load_data_from_db)

    # ===== Notifications (live updates) =====
    def update_notifications(self):
        try:
            now = datetime.datetime.now()
            ten_min_ago = now - datetime.timedelta(minutes=5)
            self.cursor.execute("""
                SELECT patient_id, bed_no, admitted_at
                FROM patient_admitted
                WHERE admitted_at >= %s
                ORDER BY admitted_at DESC
            """, (ten_min_ago,))
            admissions = self.cursor.fetchall()

            self.notif_text.delete(1.0, END)
            if not admissions:
                self.notif_text.insert(END, "No new admissions in the last 5 minutes.\n")
            else:
                for row in admissions:
                    self.notif_text.insert(END, f"🟢 Patient {row[0]} admitted to Bed {row[1]} at {row[2].strftime('%H:%M:%S')}\n")
        except Exception as e:
            print("Notification Error:", e)

        self.root.after(5000, self.update_notifications)

    # ===== Open windows =====
    def open_beds(self):
        DoctorBedView()

    def open_appointments(self):
        AppointmentsDashboard(self.username)

    def open_search_patients(self):
        Search_Patients(self.root)

    def open_patient_admitted(self):
        PatientAdmittedUI()

    def open_analytics(self):
        import sys
        from analytics import HospitalDashboard
        app = QApplication.instance()  # Check if QApplication already exists
        if not app:
            app = QApplication(sys.argv)
    
        dashboard = HospitalDashboard()
        dashboard.show()
        app.exec_()

    def open_activity_log(self):
        ActivityLogUI()
    def open_patients(self):
        PatientHistory(self.root)

    # ===== Login/Logout =====
    def record_login(self):
        try:
            self.cursor.execute("""
                INSERT INTO activity_log(username, role, login_at) VALUES (%s, 'Doctor', NOW())
            """, (self.username,))
            self.db.commit()
            self.cursor.execute("SELECT LAST_INSERT_ID()")
            return self.cursor.fetchone()[0]
        except Exception as e:
            print("Error recording login:", e)
            return None

    def logout(self):
        try:
            if self.activity_id:
                self.cursor.execute("""
                    UPDATE activity_log SET logout_at=NOW() WHERE id=%s
                """, (self.activity_id,))
                self.db.commit()
        except Exception as e:
            print("Error updating logout:", e)
        self.root.destroy()


# ===== Run Dashboard =====

if __name__ == "__main__":
    DoctorDashboardUI("namita")

