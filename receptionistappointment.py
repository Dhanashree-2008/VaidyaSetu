from tkinter import *
from tkinter.ttk import Treeview
from PIL import Image, ImageTk
from DBconnect import DBConnection
from DoneAppointments import DoneAppointments
from cancelledappoitments import CancelledAppointments
from receptionistpendingappointment import PendingAppointments

BG_COLOR = "#f0f4f8"
SIDEBAR_BG = "#227C9D"
TEXT_COLOR = "#ffffff"
ACCENT_COLOR = "#17a2b8"
BOX_COLORS = {
    "Total": "#227C9D",
    "Pending": "#f4a261",
    "Done": "#2a9d8f",
    "Cancelled": "#e63946"
}

class AppointmentsDashboard:
    def __init__(self):
        self.root = Tk()
        self.root.title("Appointments Dashboard")
        self.root.geometry("1300x800")
        self.root.configure(bg=BG_COLOR)
        self.root.resizable(True, True)

        # === Database Connection ===
        self.db = DBConnection("localhost", "root", "Dhanu@6790", "hospital")
        self.cursor = self.db.get_cursor()

        # === GUI Layout ===
        self.create_gui()
        self.load_stats()
        self.root.mainloop()

    def create_gui(self):
        self.create_sidebar()
        self.create_main_area()

    # === SIDEBAR ===
    def create_sidebar(self):
        sidebar = Frame(self.root, bg=SIDEBAR_BG, width=220)
        sidebar.pack(side="left", fill="y")
        sidebar.pack_propagate(False)

        # Logo Section
        logo_frame = Frame(sidebar, bg=SIDEBAR_BG)
        logo_frame.pack(pady=40)

        try:
            logo_img = Image.open("./Images/FINAL_LOGO.png")
            logo_img = logo_img.resize((120, 120))
            self.logo_photo = ImageTk.PhotoImage(logo_img)
            Label(logo_frame, image=self.logo_photo, bg=SIDEBAR_BG).pack()
        except Exception as e:
            Label(logo_frame, text="🏥", font=("Helvetica", 32),
                  bg=SIDEBAR_BG, fg="white").pack()

        Label(logo_frame, text="",
              font=("Helvetica", 16, "bold"), bg=SIDEBAR_BG,
              fg="white", pady=10).pack()

        # No “Home” button here (removed)

    # === MAIN AREA ===
    def create_main_area(self):
        main_area = Frame(self.root, bg=BG_COLOR)
        main_area.pack(side="left", fill="both", expand=True, padx=25, pady=25)

        # Header
        header_frame = Frame(main_area, bg=BG_COLOR)
        header_frame.pack(fill="x", pady=(0, 20))
        
        Label(header_frame, text="Appointments Dashboard",
              font=("Helvetica", 24, "bold"), bg=BG_COLOR, fg="#343a40").pack(side="left")
        
        refresh_btn = Button(header_frame, text="🔄 Refresh",
                             font=("Helvetica", 10, "bold"), bg=ACCENT_COLOR,
                             fg="white", padx=15, command=self.load_stats)
        refresh_btn.pack(side="right")
        self.create_hover_effect(refresh_btn, ACCENT_COLOR, "#138496")

        # Stats and Data
        self.create_stats_section(main_area)
        self.create_appointments_table(main_area)
        self.create_action_buttons(main_area)

    # === STATS SECTION ===
    def create_stats_section(self, parent):
        stats_container = Frame(parent, bg=BG_COLOR)
        stats_container.pack(fill="x", pady=(0, 25))

        self.stats_boxes = {}
        stats_data = [
            ("Total", BOX_COLORS["Total"], "📈"),
            ("Pending", BOX_COLORS["Pending"], "⏳"),
            ("Done", BOX_COLORS["Done"], "✅"),
            ("Cancelled", BOX_COLORS["Cancelled"], "❌")
        ]

        for key, color, icon in stats_data:
            box_frame = Frame(stats_container, bg=color, relief="raised", bd=2, padx=20, pady=15)
            box_frame.pack(side="left", expand=True, fill="both", padx=8)
            
            if key == "Done":
                box_frame.bind("<Button-1>", self.open_done_appointments)
            elif key == "Cancelled":
                box_frame.bind("<Button-1>", self.open_cancelled_appointments)
            elif key == "Pending":
                box_frame.bind("<Button-1>", self.open_pending_appointments)
            else:
                box_frame.bind("<Button-1>", self.open_all_appointments)

            # Icon & Title
            icon_frame = Frame(box_frame, bg=color)
            icon_frame.pack(anchor="w")
            Label(icon_frame, text=icon, font=("Helvetica", 14),
                  bg=color, fg="white").pack(side="left")
            Label(icon_frame, text=key, font=("Helvetica", 12, "bold"),
                  bg=color, fg="white").pack(side="left", padx=(8, 0))

            # Count Label
            count_label = Label(box_frame, text="0", font=("Helvetica", 32, "bold"),
                                bg=color, fg="white")
            count_label.pack(anchor="w", pady=(10, 0))
            self.stats_boxes[key] = count_label

    # === TABLE SECTION ===
    def create_appointments_table(self, parent):
        table_container = Frame(parent, bg="white", relief="solid", bd=1, padx=15, pady=15)
        table_container.pack(fill="both", expand=True, pady=(0, 20))

        header_frame = Frame(table_container, bg="white")
        header_frame.pack(fill="x", pady=(0, 15))
        
        Label(header_frame, text="Today's Appointments",
              font=("Helvetica", 16, "bold"), bg="white", fg="#343a40").pack(side="left")
        Label(header_frame, text="🕒 Real-time updates",
              font=("Helvetica", 10), bg="white", fg="#6c757d").pack(side="right")

        columns = ("Patient ID", "Patient Name", "Doctor", "Date", "Status")
        self.tree = Treeview(table_container, columns=columns, show="headings", height=12)

        widths = [120, 200, 150, 150, 120]
        for col, w in zip(columns, widths):
            self.tree.heading(col, text=col)
            self.tree.column(col, width=w, anchor="center")

        scrollbar = Scrollbar(table_container, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

    # === ACTION BUTTONS ===
    def create_action_buttons(self, parent):
        btn_container = Frame(parent, bg=BG_COLOR)
        btn_container.pack(fill="x", pady=10)

        buttons = [
            ("📋 View All Appointments", "#6f42c1", self.open_all_appointments),
            ("⏳ Pending Appointments", BOX_COLORS["Pending"], self.open_pending_appointments),
            ("✅ Done Appointments", BOX_COLORS["Done"], self.open_done_appointments),
            ("❌ Cancelled Appointments", BOX_COLORS["Cancelled"], self.open_cancelled_appointments)
        ]

        for text, color, cmd in buttons:
            btn = Button(btn_container, text=text, font=("Helvetica", 11, "bold"),
                         bg=color, fg="white", padx=20, pady=12, command=cmd)
            btn.pack(side="left", expand=True, fill="x", padx=5)
            self.create_hover_effect(btn, color, self.darken_color(color))

    # === UTILITIES ===
    def create_hover_effect(self, widget, normal, hover):
        widget.bind("<Enter>", lambda e: widget.config(bg=hover))
        widget.bind("<Leave>", lambda e: widget.config(bg=normal))

    def darken_color(self, color):
        r = max(0, int(color[1:3], 16) - 20)
        g = max(0, int(color[3:5], 16) - 20)
        b = max(0, int(color[5:7], 16) - 20)
        return f"#{r:02x}{g:02x}{b:02x}"

    # === DATABASE & REFRESH ===
    def load_stats(self):
        try:
            self.cursor.execute("SELECT COUNT(*) FROM appointments")
            total = self.cursor.fetchone()[0]
            self.stats_boxes["Total"].config(text=str(total))

            self.cursor.execute("SELECT COUNT(*) FROM appointments WHERE status='Pending'")
            pending = self.cursor.fetchone()[0]
            self.stats_boxes["Pending"].config(text=str(pending))

            self.cursor.execute("SELECT COUNT(*) FROM appointments WHERE status='Done'")
            done = self.cursor.fetchone()[0]
            self.stats_boxes["Done"].config(text=str(done))

            self.cursor.execute("SELECT COUNT(*) FROM appointments WHERE status='Cancelled'")
            cancelled = self.cursor.fetchone()[0]
            self.stats_boxes["Cancelled"].config(text=str(cancelled))

            self.cursor.execute("""
                SELECT a.patient_id, p.name, a.doctor_name,
                       DATE_FORMAT(a.appt_date, '%Y-%m-%d %H:%i'), a.status
                FROM appointments a
                JOIN patients p ON a.patient_id = p.patient_id
                WHERE DATE(a.appt_date) = CURDATE()
                ORDER BY a.appt_date
            """)
            rows = self.cursor.fetchall()

            for i in self.tree.get_children():
                self.tree.delete(i)

            for i, row in enumerate(rows):
                tag = 'even' if i % 2 == 0 else 'odd'
                self.tree.insert("", "end", values=row, tags=(tag,))
            self.tree.tag_configure('even', background='#f8f9fa')
            self.tree.tag_configure('odd', background='white')

        except Exception as e:
            print("Error:", e)

        self.root.after(10000, self.load_stats)

    # === VIEW FUNCTIONS ===
    def open_all_appointments(self, event=None):
        from appointment_past import AllAppointments
        AllAppointments(self.root, self.db)

    def open_pending_appointments(self, event=None):
        PendingAppointments(self.root, self.db)

    def open_done_appointments(self, event=None):
        DoneAppointments(self.root, self.db)

    def open_cancelled_appointments(self, event=None):
        CancelledAppointments(self.root, self.db)


if __name__ == "__main__":
    AppointmentsDashboard()
