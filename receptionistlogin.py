import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import os
import hashlib
from DBconnect import DBConnection

class Login_Page:
    def __init__(self, parent=None):
        self.db = DBConnection("localhost", "root", "Dhanu@6790", "hospital")

        # ------------------- Use Toplevel or Tk -------------------
        self.window = tk.Toplevel(parent) if parent else tk.Tk()
        self.window.title("Divekar Hospital - Login")

        # ------------------- Make window maximized -------------------
        self.window.state("zoomed")
        self.window.configure(bg="#F5F5F5")
        self.window.resizable(True, True)

        self.gui_design()

        if not parent:
            self.window.mainloop()

    def gui_design(self):
        # Header
        header = tk.Frame(self.window, bg="#227C9D", height=100)
        header.pack(fill="x")

        # Logo
        logo_path = "./Images/only symbol.png"

        # Title
        title = tk.Label(header, text="VAIDYA SETU", font=("Helvetica", 28, "bold"),
                         fg="white", bg="#227C9D")
        title.place(relx=0.5, rely=0.5, anchor="center")

        # Orange strip
        tk.Frame(self.window, bg="#e68a3f", height=6).pack(fill="x")

        # Login Title
        tk.Label(self.window, text="🔑 Login", font=("Georgia", 20, "bold"),
                 fg="#e68a3f", bg="#F5F5F5").pack(pady=(30, 15))

        tk.Label(self.window, text="Your Gateway to Health",
                 font=("Georgia", 16, "italic"),
                 fg="#227C9D", bg="#F5F5F5").pack(pady=(0, 20))

        # Center Frame
        self.frame = tk.Frame(self.window, bg="white", bd=3, relief="ridge")
        self.frame.place(relx=0.5, rely=0.55, anchor="center", width=500, height=350)

        # Username
        username_frame = tk.Frame(self.frame, bg="white")
        username_frame.pack(anchor="w", padx=25, pady=(20, 0))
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
        self.password_entry.pack(pady=(0, 20))

        # Buttons
        btn_frame = tk.Frame(self.frame, bg="white")
        btn_frame.pack(pady=(0, 10), padx=25, fill="x")
        tk.Button(btn_frame, text="Login", font=("Helvetica", 14, "bold"),
                  bg="#e68a3f", fg="white", width=16, relief="flat",
                  command=self.handleLogin).pack(side="left", expand=True, padx=5)
        tk.Button(btn_frame, text="Sign-in", font=("Helvetica", 14, "bold"),
                  bg="#e68a3f", fg="white", width=16, relief="flat",
                  command=self.open_signin).pack(side="right", expand=True, padx=5)

        # Footer
        tk.Label(self.window, text="VaidyaSetu • Est. 2025",
                 font=("Courier New", 12), fg="#227C9D", bg="#F5F5F5").pack(side="bottom", pady=15)

    def handleLogin(self):
        username = self.username_entry.get()
        password = self.password_entry.get()

        if not username or not password:
            messagebox.showwarning("Warning", "Username or Password cannot be blank")
            return

        cursor = self.db.get_cursor()
        if not cursor:
            messagebox.showerror("Error", "Database not connected")
            return

        hashed_password = hashlib.sha256(password.encode()).hexdigest()

        try:
            query = "SELECT * FROM receptionist WHERE username = %s AND password = %s"
            cursor.execute(query, (username, hashed_password))
            result = cursor.fetchone()

            if result:
                receptionist_name = result[1]  # assuming 2nd column is name

                # Insert into activity_log table
                try:
                    insert_query = "INSERT INTO activity_log (username, role, login_at) VALUES (%s, %s, NOW())"
                    cursor.execute(insert_query, (receptionist_name, "Receptionist"))
                    self.db.commit()
                except Exception as e:
                    messagebox.showerror("DB Error", f"Failed to insert into activity_log: {e}")

                messagebox.showinfo("Success", "Login Successful")

                # Import and open Receptionist Dashboard
                from Receptionist_dashboard import ReceptionistDashboard
                self.window.destroy()  # Close login window
                dashboard = ReceptionistDashboard(username=receptionist_name)
                dashboard.mainloop()

            else:
                messagebox.showerror("Error", "Invalid Username or Password")

        except Exception as e:
            messagebox.showerror("Database Error", str(e))

    def open_signin(self):
        try:
            from receptionistSignin import SignIn_Page_receptionist
            self.window.withdraw()
            SignIn_Page_receptionist(self.window)
        except Exception as e:
            messagebox.showerror("Error", f"Unable to open Sign-in page:\n{e}")

'''
if __name__ == "__main__":
    Login_Page()
'''