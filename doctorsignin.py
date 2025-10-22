import tkinter as tk
from tkinter import ttk, messagebox
import re
import hashlib
from DBconnect import DBConnection

class SignIn_Page_receptionist:
    def __init__(self, parent=None):
        self.db = DBConnection("localhost", "root", "Dhanu@6790", "hospital")

        self.window = tk.Toplevel(parent) if parent else tk.Tk()
        self.window.title("Divekar Hospital - Sign In")

        # ------------------- Make window maximized -------------------
        self.window.state("zoomed")
        self.window.configure(bg="#F5F5F5")
        self.window.resizable(True, True)

        self.gui_design()

        if not parent:
            self.window.mainloop()

    def gui_design(self):
        header = tk.Frame(self.window, bg="#227C9D", height=100)
        header.pack(fill="x")

        title = tk.Label(header, text="VAIDYA SETU", font=("Helvetica", 28, "bold"),
                         fg="white", bg="#227C9D")
        title.place(relx=0.5, rely=0.5, anchor="center")

        tk.Frame(self.window, bg="#e68a3f", height=6).pack(fill="x")

        login_title = tk.Label(self.window, text="📝 Sign In", font=("Georgia", 20, "bold"),
                               fg="#e68a3f", bg="#F5F5F5")
        login_title.pack(pady=(30, 15))

        welcome = tk.Label(self.window, text="Register New Account", font=("Georgia", 16, "italic"),
                           fg="#227C9D", bg="#F5F5F5")
        welcome.pack(pady=(0, 20))

        # Center Frame
        self.frame = tk.Frame(self.window, bg="white", bd=3, relief="ridge")
        self.frame.place(relx=0.5, rely=0.55, anchor="center", width=500, height=400)

        # Name
        name_frame = tk.Frame(self.frame, bg="white")
        name_frame.pack(anchor="w", padx=25, pady=(20, 0))
        tk.Label(name_frame, text="👤", font=("Arial", 14), bg="white").pack(side="left")
        tk.Label(name_frame, text="Name:", font=("Arial", 14), bg="white").pack(side="left", padx=(5, 0))
        self.name_entry = ttk.Entry(self.frame, width=36, font=("Arial", 12))
        self.name_entry.pack(pady=(0, 15))

        # Username
        username_frame = tk.Frame(self.frame, bg="white")
        username_frame.pack(anchor="w", padx=25)
        tk.Label(username_frame, text="👤", font=("Arial", 14), bg="white").pack(side="left")
        tk.Label(username_frame, text="Username:", font=("Arial", 14), bg="white").pack(side="left", padx=(5, 0))
        self.username_entry = ttk.Entry(self.frame, width=36, font=("Arial", 12))
        self.username_entry.pack(pady=(0, 15))

        # Password
        password_frame = tk.Frame(self.frame, bg="white")
        password_frame.pack(anchor="w", padx=25)
        tk.Label(password_frame, text="🔒", font=("Arial", 14), bg="white").pack(side="left")
        tk.Label(password_frame, text="Password:", font=("Arial", 14), bg="white").pack(side="left", padx=(5, 0))
        self.password_entry = ttk.Entry(self.frame, width=36, show="*", font=("Arial", 12))
        self.password_entry.pack(pady=(0, 15))

        # Phone
        phone_frame = tk.Frame(self.frame, bg="white")
        phone_frame.pack(anchor="w", padx=25)
        tk.Label(phone_frame, text="📱", font=("Arial", 14), bg="white").pack(side="left")
        tk.Label(phone_frame, text="Phone:", font=("Arial", 14), bg="white").pack(side="left", padx=(5, 0))
        self.phone_entry = ttk.Entry(self.frame, width=36, font=("Arial", 12))
        self.phone_entry.pack(pady=(0, 20))

        # Submit Button
        tk.Button(self.frame, text="Submit", font=("Helvetica", 14, "bold"),
                  bg="#e68a3f", fg="white", width=22, relief="flat",
                  command=self.handleSignIn).pack(pady=(10, 0))

        footer = tk.Label(self.window, text="VaidyaSetu • Est. 2025", font=("Courier New", 12),
                          fg="#227C9D", bg="#F5F5F5")
        footer.pack(side="bottom", pady=15)

    def is_valid_phone(self, phone):
        return re.fullmatch(r"[6-9]\d{9}", phone) is not None

    def handleSignIn(self):
        name = self.name_entry.get().strip()
        username = self.username_entry.get().strip()
        phone = self.phone_entry.get().strip()
        password = self.password_entry.get().strip()

        if not name or not username or not phone or not password:
            messagebox.showwarning("Warning", "Please fill all fields.")
            return

        if not self.is_valid_phone(phone):
            messagebox.showwarning("Invalid Phone", "Enter a valid 10-digit phone number starting with 6-9.")
            return

        hashed_password = hashlib.sha256(password.encode()).hexdigest()

        cursor = self.db.get_cursor()
        if not cursor:
            messagebox.showerror("Error", "Database not connected.")
            return

        try:
            query = "INSERT INTO receptionist (name, username, password, phone) VALUES (%s, %s, %s, %s)"
            cursor.execute(query, (name, username, hashed_password, phone))
            self.db.commit()
            messagebox.showinfo("Success", "Receptionist registered successfully!")
            self.window.destroy()
        except Exception as e:
            messagebox.showerror("Database Error", str(e))

'''
if __name__ == "__main__":
    SignIn_Page_receptionist()
'''