import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
class Login_Page:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Divekar Hospital - Login")
        self.root.geometry("512x360")
        self.root.configure(bg="#F5F5F5")
        self.root.resizable(False, False)
        self.gui_design()
        self.root.mainloop()

    def gui_design(self):
        # Top blue header
        header = tk.Frame(self.root, bg="#227C9D", height=60)
        header.pack(fill="x")

        # Logo (left side)
        logo_img = Image.open("./Images/image-removebg-preview.png")  
        logo_img = logo_img.resize((100, 60))
        self.logo_photo = ImageTk.PhotoImage(logo_img)
        logo_label = tk.Label(header, image=self.logo_photo, bg="#227C9D")
        logo_label.pack(side="left", padx=10, pady=10)

        # Title
        title = tk.Label(header, text="VAIDYA SETU", font=("Helvetica", 20, "bold"), fg="white", bg="#227C9D")
        title.pack(side="left", padx=50)

        # Login frame
        self.frame = tk.Frame(self.root, bg="white", bd=2, relief="groove")
        self.frame.place(relx=0.5, rely=0.59, anchor="center", width=350, height=220)

        # Username
        label_username = tk.Label(self.frame, text="Username:", font=("Arial", 12), bg="white")
        label_username.pack(anchor="w", padx=20, pady=(15, 0))
        self.username_entry = ttk.Entry(self.frame, width=30)
        self.username_entry.insert(0, "")
        self.username_entry.pack(pady=(0, 10))

        # Password
        label_password = tk.Label(self.frame, text="Password:", font=("Arial", 12), bg="white")
        label_password.pack(anchor="w", padx=20)
        self.password_entry = ttk.Entry(self.frame, width=30, show="*")
        self.password_entry.insert(0, "")
        self.password_entry.pack(pady=(0, 15))

        # Login button
        login_button = tk.Button(self.frame, text="Login", font=("Helvetica", 12, "bold"),
                                 bg="#e68a3f", fg="white", width=20, relief="flat",command=self.handleLogin)
        login_button.pack(pady=(0,10))
        #Signin button
        Signin_button = tk.Button(self.frame, text="Sign-in", font=("Helvetica", 12, "bold"),
                                 bg="#e68a3f", fg="white", width=20, relief="flat",command=self.handleLogin)
        Signin_button.pack()
    def handleLogin(self):
        username=self.username_entry.get()
        password=self.password_entry.get()
        if username=="":
            messagebox.showwarning("showwarning", "username is blank") 
            return
        elif password=="":
            messagebox.showwarning("showwarning", "password is blank") 
            return
        elif username=="" and password=="":
            messagebox.showwarning("showwarning", "please type username and password")
            return
        else:

            messagebox.showinfo("showinfo", "Login Succesful")

# Run the GUI
Login_Page()
