from tkinter import *
from tkinter.ttk import Treeview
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
        self.root.title("Appointments Dashboard | Divekar Hospital")
        self.root.geometry("1300x800")
        self.root.configure(bg=BG_COLOR)
        self.root.resizable(True, True)

        # DB Connection
        self.db = DBConnection("localhost", "root", "Dhanu@6790", "hospital")
        self.cursor = self.db.get_cursor()

        # GUI Design
        self.create_gui()
        self.load_stats()
        self.root.mainloop()

    def create_gui(self):
        self.create_sidebar()
        self.create_main_area()

    def create_sidebar(self):
        sidebar = Frame(self.root, bg=SIDEBAR_BG, width=200)
        sidebar.pack(side="left", fill="y")
        sidebar.pack_propagate(False)

        # Hospital Logo/Title
        title_frame = Frame(sidebar, bg=SIDEBAR_BG)
        title_frame.pack(pady=40, padx=10)
        
        Label(title_frame, text="🏥", font=("Helvetica", 24), 
              bg=SIDEBAR_BG, fg="white").pack()
        Label(title_frame, text="DIVEKAR\nHOSPITAL", 
              font=("Helvetica", 16, "bold"), bg=SIDEBAR_BG, 
              fg="white", justify="center").pack(pady=10)

        # Navigation Menu
        nav_frame = Frame(sidebar, bg=SIDEBAR_BG)
        nav_frame.pack(pady=20)

        menu_items = [
            ("🏡 Home", self.show_dashboard),
        
        ]

        for text, command in menu_items:
            btn = Button(nav_frame, text=text, font=("Helvetica", 12),
                        bg=SIDEBAR_BG, fg="white", bd=0, anchor="w",
                        padx=20, pady=12, width=15, command=command)
            btn.pack(pady=5, fill="x")
            self.create_hover_effect(btn, SIDEBAR_BG, "#1a6a8b")

    def create_main_area(self):
        main_area = Frame(self.root, bg=BG_COLOR)
        main_area.pack(side="left", fill="both", expand=True, padx=25, pady=25)

        # Header
        header_frame = Frame(main_area, bg=BG_COLOR)
        header_frame.pack(fill="x", pady=(0, 20))
        
        Label(header_frame, text="Appointments Dashboard", 
              font=("Helvetica", 24, "bold"), bg=BG_COLOR, 
              fg="#343a40").pack(side="left")
        
        # Refresh button
        refresh_btn = Button(header_frame, text="🔄 Refresh", 
                           font=("Helvetica", 10), bg=ACCENT_COLOR, 
                           fg="white", padx=15, command=self.load_stats)
        refresh_btn.pack(side="right")
        self.create_hover_effect(refresh_btn, ACCENT_COLOR, "#138496")

        # Stats Section
        self.create_stats_section(main_area)
        
        # Today's Appointments Section
        self.create_appointments_table(main_area)
        
        # Action Buttons
        self.create_action_buttons(main_area)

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
            box_frame = Frame(stats_container, bg=color, relief="raised", 
                            bd=2, padx=20, pady=15)
            box_frame.pack(side="left", expand=True, fill="both", padx=8)
            
            # Make boxes clickable
            if key == "Done":
                box_frame.bind("<Button-1>", self.open_done_appointments)
            elif key == "Cancelled":
                box_frame.bind("<Button-1>", self.open_cancelled_appointments)
            elif key == "Pending":
                box_frame.bind("<Button-1>", self.open_pending_appointments)
            else:
                box_frame.bind("<Button-1>", self.open_all_appointments)

            # Icon and title
            icon_frame = Frame(box_frame, bg=color)
            icon_frame.pack(anchor="w")
            Label(icon_frame, text=icon, font=("Helvetica", 14), 
                  bg=color, fg="white").pack(side="left")
            Label(icon_frame, text=key, font=("Helvetica", 12, "bold"), 
                  bg=color, fg="white").pack(side="left", padx=(8, 0))

            # Count
            count_label = Label(box_frame, text="0", font=("Helvetica", 32, "bold"), 
                              bg=color, fg="white")
            count_label.pack(anchor="w", pady=(10, 0))
            self.stats_boxes[key] = count_label

    def create_appointments_table(self, parent):
        table_container = Frame(parent, bg="white", relief="solid", 
                              bd=1, padx=15, pady=15)
        table_container.pack(fill="both", expand=True, pady=(0, 20))

        # Table header
        header_frame = Frame(table_container, bg="white")
        header_frame.pack(fill="x", pady=(0, 15))
        
        Label(header_frame, text="Today's Appointments", 
              font=("Helvetica", 16, "bold"), bg="white", 
              fg="#343a40").pack(side="left")
        
        Label(header_frame, text="🕒 Real-time updates", 
              font=("Helvetica", 10), bg="white", fg="#6c757d").pack(side="right")

        # Treeview with styling
        columns = ("Patient ID", "Patient Name", "Doctor", "Date", "Status")
        self.tree = Treeview(table_container, columns=columns, show="headings", height=12)
        
        # Configure columns
        column_widths = [120, 200, 150, 150, 120]
        for col, width in zip(columns, column_widths):
            self.tree.heading(col, text=col)
            self.tree.column(col, width=width, anchor="center")

        # Add scrollbar
        scrollbar = Scrollbar(table_container, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

    def create_action_buttons(self, parent):
        btn_container = Frame(parent, bg=BG_COLOR)
        btn_container.pack(fill="x", pady=10)

        button_configs = [
            ("📋 View All Appointments", "#6f42c1", self.open_all_appointments),
            ("⏳ Pending Appointments", BOX_COLORS["Pending"], self.open_pending_appointments),
            ("✅ Done Appointments", BOX_COLORS["Done"], self.open_done_appointments),
            ("❌ Cancelled Appointments", BOX_COLORS["Cancelled"], self.open_cancelled_appointments)
        ]

        for text, color, command in button_configs:
            btn = Button(btn_container, text=text, font=("Helvetica", 11, "bold"),
                        bg=color, fg="white", padx=20, pady=12, 
                        command=command)
            btn.pack(side="left", expand=True, fill="x", padx=5)
            self.create_hover_effect(btn, color, self.darken_color(color))

    def create_hover_effect(self, widget, normal_color, hover_color):
        def on_enter(e):
            widget.config(bg=hover_color)
        
        def on_leave(e):
            widget.config(bg=normal_color)
        
        widget.bind("<Enter>", on_enter)
        widget.bind("<Leave>", on_leave)

    def darken_color(self, color):
        # Simple color darkening for hover effect
        r = max(0, int(color[1:3], 16) - 20)
        g = max(0, int(color[3:5], 16) - 20)
        b = max(0, int(color[5:7], 16) - 20)
        return f"#{r:02x}{g:02x}{b:02x}"

    def load_stats(self):
        try:
            # Total appointments
            self.cursor.execute("SELECT COUNT(*) FROM appointments")
            total = self.cursor.fetchone()[0]
            self.stats_boxes["Total"].config(text=str(total))

            # Pending appointments
            self.cursor.execute("SELECT COUNT(*) FROM appointments WHERE status='Pending'")
            pending = self.cursor.fetchone()[0]
            self.stats_boxes["Pending"].config(text=str(pending))

            # Done appointments
            self.cursor.execute("SELECT COUNT(*) FROM appointments WHERE status='Done'")
            done = self.cursor.fetchone()[0]
            self.stats_boxes["Done"].config(text=str(done))

            # Cancelled appointments
            self.cursor.execute("SELECT COUNT(*) FROM appointments WHERE status='Cancelled'")
            cancelled = self.cursor.fetchone()[0]
            self.stats_boxes["Cancelled"].config(text=str(cancelled))

            # Today's appointments
            self.cursor.execute("""
                SELECT a.patient_id, p.name, a.doctor_name, 
                       DATE_FORMAT(a.appt_date, '%Y-%m-%d %H:%i'), a.status
                FROM appointments a
                JOIN patients p ON a.patient_id = p.patient_id
                WHERE DATE(a.appt_date) = CURDATE()
                ORDER BY a.appt_date
            """)
            rows = self.cursor.fetchall()
            
            # Clear existing data
            for item in self.tree.get_children():
                self.tree.delete(item)
            
            # Insert new data with alternating colors
            for i, row in enumerate(rows):
                tag = 'evenrow' if i % 2 == 0 else 'oddrow'
                self.tree.insert("", "end", values=row, tags=(tag,))

            # Configure row colors
            self.tree.tag_configure('evenrow', background='#f8f9fa')
            self.tree.tag_configure('oddrow', background='white')

        except Exception as e:
            print("Database error:", e)

        # Auto-refresh every 10 seconds
        self.root.after(10000, self.load_stats)

    # Navigation methods
    def show_dashboard(self):
        print("Showing Dashboard")

    def show_patients(self):
        print("Showing Patients")

    def show_doctors(self):
        print("Showing Doctors")

    def show_settings(self):
        print("Showing Settings")

    # Appointment viewing methods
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