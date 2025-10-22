from tkinter import *
from tkinter.ttk import Treeview
from PIL import Image, ImageTk
import datetime
from DBconnect import DBConnection

class DoctorDashboardUI:
    def __init__(self):
        self.root = Tk()
        self.root.title("Doctor Dashboard | Divekar Hospital")
        self.root.geometry("1440x900")
        self.root.configure(bg="#f0f2f5")

        # Database connection
        self.db = DBConnection("localhost", "root", "Dhanu@6790", "hospital")
        self.cursor = self.db.get_cursor()

        self.gui_design()
        self.load_data_from_db()
        self.auto_refresh()
        self.root.mainloop()

    def gui_design(self):
        # ===== Sidebar =====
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
        menu_items = ["Dashboard", "Bed Status", "Logout"]
        for item in menu_items:
            btn = Button(sidebar, text=item, bg="#1a5f73", fg="white",
                         font=("Arial", 12, "bold"), relief=FLAT, padx=10, pady=10)
            btn.pack(fill="x", pady=5, padx=10)

        # ===== Topbar =====
        topbar = Frame(self.root, bg="#f5f5f5", height=60)
        topbar.pack(side="top", fill="x")
        Label(topbar, text="Doctor Dashboard", font=("Arial", 14, "bold"),
              bg="#f5f5f5").pack(side="left", padx=20)
        Label(topbar, text=datetime.datetime.now().strftime("%d-%m-%Y %H:%M"),
              font=("Arial", 12), bg="#f5f5f5").pack(side="left", padx=20)
        Button(topbar, text="\U0001F464", bg="#f5f5f5", font=("Arial", 14),
               relief=FLAT).pack(side="right", padx=20)

        # ===== Main Area =====
        self.main_area = Frame(self.root, bg="#f0f2f5")
        self.main_area.pack(side="left", fill="both", expand=True, padx=20, pady=10)

        # ===== Quick Stats Cards =====
        self.stats_frame = Frame(self.main_area, bg="#f0f2f5")
        self.stats_frame.pack(fill="x", pady=10)

        self.cards = {}
        for title, color in [
            ("Total Beds", "#e68a3f"),
            ("Occupied Beds", "#e63946"),
            ("Empty Beds", "#2a9d8f")
        ]:
            card = Frame(self.stats_frame, bg=color, bd=0, relief="raised", padx=20, pady=20)
            card.pack(side="left", expand=True, padx=10, fill="both")
            Label(card, text=title, font=("Arial", 12, "bold"), bg=color, fg="white").pack(anchor="w")
            val_label = Label(card, text="0", font=("Arial", 20, "bold"), bg=color, fg="white")
            val_label.pack(anchor="w", pady=(10,0))
            self.cards[title] = val_label

        # ===== Bed Occupancy Table =====
        bed_frame = Frame(self.main_area, bg="white", bd=1, relief="solid", padx=10, pady=10)
        bed_frame.pack(fill="both", expand=True, pady=10)
        Label(bed_frame, text="🛏️ Bed Occupancy & Patient Details",
              font=("Georgia", 14, "bold"), bg="white").pack(pady=(0,10))

        columns = ("Bed No", "Patient Name", "Age", "Disease", "Status")
        self.tree = Treeview(bed_frame, columns=columns, show="headings", height=15)
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=120, anchor="center")
        self.tree.pack(fill="both", expand=True)

    def load_data_from_db(self):
        # Fetch table data
        self.cursor.execute("SELECT bed_no, patient_name, age, disease, status FROM beds ORDER BY bed_no")
        records = self.cursor.fetchall()

        # Clear table
        self.tree.delete(*self.tree.get_children())

        # Insert rows
        for row in records:
            self.tree.insert("", "end", values=row)

        # Update stats
        total = len(records)
        occupied = sum(1 for r in records if r[4].lower() == "occupied")
        empty = total - occupied

        self.cards["Total Beds"].config(text=str(total))
        self.cards["Occupied Beds"].config(text=str(occupied))
        self.cards["Empty Beds"].config(text=str(empty))

    def auto_refresh(self):
        self.load_data_from_db()
        self.root.after(5000, self.auto_refresh)  # refresh every 5 sec


if __name__ == "__main__":
    DoctorDashboardUI()
