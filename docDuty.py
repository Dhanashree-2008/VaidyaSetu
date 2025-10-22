import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk
import os

class DoctorsOnDuty(tk.Toplevel):
    def __init__(self, parent=None):   # Accept parent (dashboard or standalone)
        super().__init__(parent)
        self.title("Doctors on Duty | Divekar Hospital")
        self.geometry("1100x600")
        self.configure(bg="#edf2f7")

        # Build sidebar + main content
        self.create_sidebar()
        self.create_main_content()

    # ---------- Sidebar ----------
    def create_sidebar(self):
        sidebar = tk.Frame(self, bg="#227C9D", width=220)
        sidebar.pack(side="left", fill="y")

        # Hospital Logo
        logo_path = "./assets/hospital_logo.png"
        if os.path.exists(logo_path):
            logo_img = Image.open(logo_path).resize((100, 100), Image.Resampling.LANCZOS)
            logo_photo = ImageTk.PhotoImage(logo_img)
            logo_label = tk.Label(sidebar, image=logo_photo, bg="#227C9D")
            logo_label.image = logo_photo
            logo_label.pack(pady=(30, 30))
        else:
            tk.Label(sidebar, text="DIVEKAR\nHOSPITAL", font=("Segoe UI", 16, "bold"),
                     bg="#227C9D", fg="white").pack(pady=30)

        # Sidebar Buttons
        for label in ["Dashboard", "Doctors", "Nurses", "Logout"]:
            btn = tk.Button(sidebar, text=label,
                            font=("Segoe UI", 12),
                            fg="white", bg="#227C9D",
                            relief="flat", bd=0, anchor="w",
                            padx=30, pady=12, cursor="hand2")
            btn.pack(fill="x", pady=2)

    # ---------- Main Content ----------
    def create_main_content(self):
        # Header
        header = tk.Frame(self, bg="white", height=60)
        header.pack(side="top", fill="x")
        tk.Label(
            header, text="Doctors on Duty",
            font=("Segoe UI", 20, "bold"), fg="#227C9D", bg="white"
        ).pack(pady=10, anchor="w", padx=20)

        # Table
        table_frame = tk.Frame(self, bg="#edf2f7")
        table_frame.pack(fill="both", expand=True, padx=20, pady=20)

        columns = ("id", "name", "specialization", "shift", "contact")
        self.doctor_table = ttk.Treeview(table_frame, columns=columns, show="headings", height=15)

        # Column Headings
        self.doctor_table.heading("id", text="Doctor ID")
        self.doctor_table.heading("name", text="Name")
        self.doctor_table.heading("specialization", text="Specialization")
        self.doctor_table.heading("shift", text="Shift")
        self.doctor_table.heading("contact", text="Contact")

        # Column Widths
        self.doctor_table.column("id", width=100, anchor="center")
        self.doctor_table.column("name", width=180, anchor="center")
        self.doctor_table.column("specialization", width=150, anchor="center")
        self.doctor_table.column("shift", width=100, anchor="center")
        self.doctor_table.column("contact", width=150, anchor="center")

        # Apply striped row styles
        self.doctor_table.tag_configure("oddrow", background="white")
        self.doctor_table.tag_configure("evenrow", background="#e6f2ff")  # light blue

        self.doctor_table.pack(fill="both", expand=True)

        # Load doctors
        self.load_doctors()

    # ---------- Load Doctors ----------
    def load_doctors(self):
        """Load doctors (sample data now, DB later)."""
        sample_doctors = [
            (101, "Dr. Pradhan", "Cardiologist", "Morning", "9876543210"),
            (102, "Dr. Mehta", "Dermatologist", "Evening", "9988776655"),
            (103, "Dr. Singh", "Pediatrician", "Night", "9123456780"),
            (104, "Dr. Iyer", "Neurologist", "Morning", "9865321470"),
            (105, "Dr. Reddy", "Orthopedic", "Evening", "9764312540"),
        ]
        for i, doc in enumerate(sample_doctors):
            if i % 2 == 0:
                self.doctor_table.insert("", "end", values=doc, tags=("evenrow",))
            else:
                self.doctor_table.insert("", "end", values=doc, tags=("oddrow",))


# ---------- Run Standalone ----------
if __name__ == "__main__":
    root = tk.Tk()
    root.withdraw()        # Hide the main root window
    DoctorsOnDuty(root)    # Open Doctors on Duty window
    root.mainloop()
