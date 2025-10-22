import tkinter as tk
from PIL import Image, ImageTk

class ReceptionistSecondInterface:
    def __init__(self):
        self.show_main_interface()

    def show_main_interface(self):
        self.window = tk.Tk()
        self.window.title("Vaidya Setu - Receptionist Dashboard")
        self.window.geometry("1440x1024")
        self.window.configure(bg="#e8dfdf")

        # ----------------- Top Bar -----------------
        self.top_bar = tk.Frame(self.window, bg="#3b8991", height=60)
        self.top_bar.pack(side="top", fill="x")

        self.title_label = tk.Label(
            self.top_bar, text="VAIDYASETU", bg="#3b8991", fg="white",
            font=("Times New Roman", 24, "bold")
        )
        self.title_label.pack(side="left", padx=20)

        self.slogan_label = tk.Label(
            self.window, text="Welcome to Vaidya Setu",
            bg="#e8dfdf", fg="black",
            font=("Times New Roman", 18, "bold")
        )
        self.slogan_label.pack(pady=(80, 40))

        # ----------------- Icon -----------------
        try:
            img = Image.open("./Images/person icon.png").resize((250, 250))
            self.icon = ImageTk.PhotoImage(img)
            self.icon_label = tk.Label(self.window, image=self.icon, bg="#e8dfdf")
        except Exception as e:
            print("Error loading icon:", e)
            self.icon_label = tk.Label(self.window, text="User Icon", bg="#e8dfdf", font=("Arial", 16))
        self.icon_label.pack(pady=10)

        # ----------------- Buttons -----------------
        self.login_button = tk.Button(
            self.window, text="Login", bg="#e68a3f", fg="white",
            font=("Arial", 14), width=30, height=2,
            command=self.handle_login
        )
        self.login_button.pack(pady=10)

        self.signup_button = tk.Button(
            self.window, text="Sign up", bg="#e68a3f", fg="white",
            font=("Arial", 14), width=30, height=2,
            command=self.handle_signup
        )
        self.signup_button.pack(pady=10)

        self.window.mainloop()

    def handle_login(self):
        from receptionistlogin import Login_Page
        self.window.withdraw()
        Login_Page(self.window)

    def handle_signup(self):
        from receptionistSignin import SignIn_Page_receptionist
        SignIn_Page_receptionist(self.window)


'''if __name__ == "__main__":
    ReceptionistSecondInterface()
'''