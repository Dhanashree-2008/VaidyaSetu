from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
class Login_Page:
    def __init__(self):
        self.window = Tk()
        self.window.title("Divekar Hospital - Login")
        self.window.geometry("512x360")
        self.window.configure(bg="#F5F5F5")
        self.window.resizable(False, False)
        self.gui_design()
        self.window.mainloop()

    def gui_design(self):
        # Top blue header
        header = Frame(self.window, bg="#227C9D", height=60)
        header.pack(fill="x")

        logo_img = Image.open("./Images/only symbol.png")  
        logo_img = logo_img.resize((100, 60))
        self.logo_photo = ImageTk.PhotoImage(logo_img)
        logo_label = Label(header, image=self.logo_photo, bg="#227C9D")
        logo_label.pack(side="left", padx=10, pady=10)

        # Title
        title = Label(header, text="VAIDYA SETU", font=("Helvetica", 20, "bold"), fg="white", bg="#227C9D")
        title.pack(side="left", padx=50)

        # Login frame
        self.frame = Frame(self.window, bg="white", bd=2, relief="groove")
        self.frame.place(relx=0.5, rely=0.59, anchor="center", width=350, height=220)

        # Username
        label_username = Label(self.frame, text="Username:", font=("Arial", 12), bg="white")
        label_username.pack(anchor="w", padx=20, pady=(15, 0))
        self.username_entry = ttk.Entry(self.frame, width=30)
        self.username_entry.insert(0, "")
        self.username_entry.pack(pady=(0, 10))

        # Password
        label_password = Label(self.frame, text="Password:", font=("Arial", 12), bg="white")
        label_password.pack(anchor="w", padx=20)
        self.password_entry = ttk.Entry(self.frame, width=30, show="*")
        self.password_entry.insert(0, "")
        self.password_entry.pack(pady=(0, 25))

        btn_frame = Frame(self.frame, bg="white")
        btn_frame.pack(pady=(0, 15), padx=20, fill="x")

        # Login button 
        login_button = Button(btn_frame, text="Login", font=("Helvetica", 12, "bold"),
                      bg="#e68a3f", fg="white", width=12, relief="flat", command=self.handleLogin)
        login_button.pack(side="left", expand=True, padx=5)

        # Sign-in 
        signin_button = Button(btn_frame, text="Sign-in", font=("Helvetica", 12, "bold"),
                       bg="#e68a3f", fg="white", width=12, relief="flat", command=self.handleLogin)
        signin_button.pack(side="right", expand=True, padx=5)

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
