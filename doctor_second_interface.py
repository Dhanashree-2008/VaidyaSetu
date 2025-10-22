
# ----------------- Doctor Second Interface -----------------
from tkinter import *
from PIL import Image, ImageTk

class doctor_Second_interface:
    def __init__(self):
        pass  

    def show_login_interface(self):
        self.window = Tk()
        self.window.title("further process")
        self.window.geometry("1440x1024")
        self.window.configure(bg="#e8dfdf")

        self.top_bar = Frame(self.window, bg="#3b8991", height=60)
        self.top_bar.pack(side=TOP, fill=X)

        self.title_label = Label(self.top_bar, text="Vaidya Setu", bg="#3b8991", fg="white",
                                 font=("Times New Roman", 24, "bold"))
        self.title_label.pack(side=LEFT, padx=20)

        self.slogan_label = Label(self.window,
                                  text="Welcome to vaidya setu ",
                                  bg="#e8dfdf", fg="black", font=("Times New Roman", 18, "bold"))
        self.slogan_label.pack(pady=(80, 40))

        img = Image.open("./Images/person icon.png").resize((250, 250))  
        self.icon = ImageTk.PhotoImage(img)
        self.icon_label = Label(self.window, image=self.icon, bg="#e8dfdf")
        self.icon_label.pack(pady=10)

        self.login_button = Button(self.window, text="Login", bg="#e68a3f", fg="white",
                                   font=("Arial", 14), width=30, height=2,
                                   command=self.handle_login)
        self.login_button.pack(pady=10)

        self.signup_button = Button(self.window, text="Sign up", bg="#e68a3f", fg="white",
                                    font=("Arial", 14), width=30, height=2,
                                    command=self.handle_signup)
        self.signup_button.pack(pady=10)
        self.window.mainloop()

    def handle_login(self):
        from doctorlogin import DoctorLogin
        if self.window.winfo_exists():
            self.window.destroy()
        DoctorLogin()

    def handle_signup(self):
        from doctorsignin import SignIn_Page_doctor
        if self.window.winfo_exists():
            self.window.destroy()
        s = SignIn_Page_doctor()
        s.gui_design()
