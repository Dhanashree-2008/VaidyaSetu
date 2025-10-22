from tkinter import *
import mysql.connector
from tkinter import messagebox
from security_gui import Security_check

class Login:

    # admin login gui
    def login_gui(self):
        self.window = Tk()
        self.window.title("Control Demo")
        self.window.geometry("1440x1024")
        self.window.configure(bg="gray91")

        # Frame Box
        self.frame = Frame(self.window, bd=3, relief=RIDGE, padx=40, pady=40, bg="white")
        self.frame.place(relx=0.5, rely=0.5, anchor=CENTER)

        # Login Title
        Label(self.frame, text="Login", font=("Arial", 28, "bold"), fg="cadetblue4", bg="white").grid(row=0, column=0, pady=10)

        # Username Label & Entry
        user_label = Label(self.frame, text="Username", bg="white", fg="black", font=12)
        user_label.grid(row=1, column=0, sticky="w", pady=5)
        self.user_entry = Entry(self.frame, width=40, relief=FLAT, highlightthickness=1, highlightbackground="black")
        self.user_entry.grid(row=2, column=0, pady=5)

        # Password 
        password_label = Label(self.frame, text="Password", bg="white", fg="black",font=12)
        password_label.grid(row=3, column=0, sticky="w", pady=5)
        password_frame = Frame(self.frame, bg="white")
        password_frame.grid(row=4, column=0)

        self.password_entry = Entry(password_frame, width=37,  highlightthickness=1, highlightbackground="black")
        self.password_entry.grid(row=0,column=0,padx=2)
        self.show_pass=False
        self.eye_button = Button(password_frame, text="\U0001F441", bg="white",command=self.handle_eye_button, borderwidth=0)
        self.eye_button.grid(row=0,column=1)

        # Button Frame 
        button_frame = Frame(self.frame, bg="white")
        button_frame.grid(row=5, column=0, pady=5)

        # Login Button
        submit_button = Button(button_frame, text="Login", command=self.handle_submit, bg='cadetblue4', fg='white', width=18)
        submit_button.grid(row=0,column=0, padx=4)

        # Reset Button
        reset_button = Button(button_frame, text="Reset", command=self.handle_reset, bg='cadetblue4', fg='white', width=18)
        reset_button.grid(row=0,column=1)
        #admin registeration if there is a new employee
        account_label = Label(self.frame, text="Create new account?", bg="white", fg="black", font=12)
        account_label.grid(row=6,column=0)
        register_button = Button(self.frame, text="Register", command=self.handle_registeration,bg='black', fg='white', width=38)
        register_button.grid(row=7, column=0, pady=5)

       

        self.window.mainloop()
    def handle_registeration(self):
        self.window.destroy()
        security=Security_check()
        security.security_gui()


    def handle_submit(self):
        username = self.user_entry.get()
        password = self.password_entry.get()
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

            self.logintodb(username, password)

    def logintodb(self, username, password):
        print("Inside bank db")
        try:
            con = mysql.connector.connect(
                host="localhost",
                user="root",
                password="",
                database="banking"
            )
            print("Connection Established")
            cur = con.cursor(dictionary=True)
            sql = "SELECT * FROM admin"
            cur.execute(sql)
            result = cur.fetchall()
            status = any(row['username'] == username and row['password'] == password for row in result)

            if status:
                messagebox.showinfo("showinfo", "Login successful") 
                self.window.destroy()
                from admin_interface import Admin 
                app =Admin()
                app.show_main_interface()
            else:
                messagebox.showinfo("showinfo", "login failed") 

        except mysql.connector.Error as err:
            print("Error:", err)

    def handle_reset(self):
        self.user_entry.delete(0, END)
        self.password_entry.delete(0, END)
    def handle_eye_button(self):
        if self.show_pass:
            self.password_entry.config(show="*")
            self.show_pass=False
        else:
            self.password_entry.config(show="")
            self.show_pass=True
    #def handle_forgot_password(self):
        #pass

