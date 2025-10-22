from tkinter import *
from PIL import Image, ImageTk

class HospitalRoot:
    def __init__(self):
        pass

    def show_root_interface(self):
        self.window = Tk()
        self.window.title("VAIDYASETU")
        self.window.geometry("1440x900")
        self.window.configure(bg="white")

        #TOP BAR
        self.top_bar = Frame(self.window, bg="#227C9D", height=60)
        self.top_bar.pack(side=TOP, fill=X)


        self.title_label = Label(self.top_bar, text="VAIDYASETU", bg="#227C9D", fg="white",
                                 font=("Times New Roman", 28, "bold"))
        self.title_label.place(relx=0.5, rely=0.5, anchor=CENTER)

        self.slogan_label = Label(self.window, text="Connecting Healthcare Digitally",
                                  bg="white", fg="#227C9D", font=("Arial", 20, "bold"))
        self.slogan_label.pack(pady=(50, 10))

        self.select_label = Label(self.window, text="Select Your Access Level",
                                  bg="white", fg="black", font=("Arial", 16, "bold"))
        self.select_label.pack(pady=(0, 30))

        self.image_frame = Frame(self.window, bg="white")
        self.image_frame.pack()

        admin_img = Image.open("./Images/doctor_animated_pic.png").resize((220, 220))
        self.admin_icon = ImageTk.PhotoImage(admin_img)
        self.admin_label = Label(self.image_frame, image=self.admin_icon, bg="white")
        self.admin_label.grid(row=0, column=0, padx=100)

        user_img = Image.open("./Images/receptionist.png").resize((220, 220))
        self.user_icon = ImageTk.PhotoImage(user_img)
        self.user_label = Label(self.image_frame, image=self.user_icon, bg="white")
        self.user_label.grid(row=0, column=1, padx=100)

        self.button_frame = Frame(self.window, bg="white")
        self.button_frame.pack(pady=(20, 0))

        self.admin_button = Button(self.button_frame, text="Doctor", bg="#e68a3f", fg="white",
                                   font=("Arial", 14, "bold"), width=18, height=2,
                                   activebackground="#cc7835", command=self.admin_access)
        self.admin_button.grid(row=0, column=0, padx=100)

        self.user_button = Button(self.button_frame, text="Receptionist", bg="#e68a3f", fg="white",
                                  font=("Arial", 14, "bold"), width=18, height=2,
                                  activebackground="#cc7835", command=self.reception_access)
        self.user_button.grid(row=0, column=1, padx=100)

        self.footer = Label(self.window, text="© 2025 Vaidya Setu ",
                            bg="white", fg="gray", font=("Arial", 10))
        self.footer.pack(side=BOTTOM, pady=10)
        self.window.mainloop()

    def admin_access(self):
        from doctor_second_interface import doctor_Second_interface
        if self.window.winfo_exists():
            self.window.destroy()
        e = doctor_Second_interface()
        e.show_login_interface()

    def reception_access(self):
        from receptionistsecondinterface import ReceptionistSecondInterface
        if self.window.winfo_exists():
            self.window.destroy()
        e=ReceptionistSecondInterface()
'''
app = HospitalRoot()
app.show_root_interface()
'''