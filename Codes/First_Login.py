from tkinter import *
from tkinter import ttk, messagebox
from PIL import ImageTk, Image

class Login:
    def login_gui(self):
        self.window = Tk()
        self.window.title("Vaidya Setu")
        self.window.geometry("400x450")
        self.window.configure(bg="#F0F2F5") 
        self.window.resizable(False, False)

        # ==== TOP HEADER ====
        header_frame = Frame(self.window, bg="#227C9D", height=100)
        header_frame.pack(fill=X)

        # Center the logo and text together in a sub-frame
        header_content = Frame(header_frame, bg="#227C9D")
        header_content.place(relx=0.5, rely=0.5, anchor=CENTER)

        try:
            logo = Image.open("./Images/image-removebg-preview.png")
            logo = logo.resize((60, 60))
            self.logo_img = ImageTk.PhotoImage(logo)
            Label(header_content, image=self.logo_img, bg="#227C9D").pack(side=LEFT, padx=(0, 10))
        except:
            pass

        Label(header_content, text="VAIDYA SETU", font=("Helvetica", 20, "bold"), 
              bg="#227C9D", fg="white").pack(side=LEFT)

        # ==== LOGIN BOX ====
        self.frame = Frame(self.window, bg="white", bd=0)
        self.frame.place(relx=0.5, rely=0.6, anchor=CENTER)

        # Custom style for entries
        style = ttk.Style()
        style.configure('Round.TEntry', borderwidth=0, relief='flat', 
                       foreground='black', padding=(10, 5, 10, 5))
        
        # Username Label and Entry
        Label(self.frame, text="Username", bg="white", fg="black", 
              font=("Helvetica", 11)).grid(row=0, column=0, sticky="w", padx=10, pady=(15, 5))
        
        user_frame = Frame(self.frame, bg="#F7FBFF", bd=0, highlightbackground="lightgray", 
                          highlightthickness=1)
        user_frame.grid(row=1, column=0, padx=10, pady=(0, 10), sticky="ew")
        self.user_entry = ttk.Entry(user_frame, width=28, style='Round.TEntry', 
                                  font=("Helvetica", 11))
        self.user_entry.pack(padx=5, pady=3, ipady=3)
        
        # Password Label and Entry
        Label(self.frame, text="Password", bg="white", fg="black", 
              font=("Helvetica", 11)).grid(row=2, column=0, sticky="w", padx=10, pady=(5, 5))
        
        pass_frame = Frame(self.frame, bg="#F7FBFF", bd=0, highlightbackground="lightgray", 
                          highlightthickness=1)
        pass_frame.grid(row=3, column=0, padx=10, pady=(0, 15), sticky="ew")
        self.password_entry = ttk.Entry(pass_frame, width=28, style='Round.TEntry', 
                                      font=("Helvetica", 11), show="*")
        self.password_entry.pack(padx=5, pady=3, ipady=3)
        
        # Rounded Login Button
        login_button = Button(self.frame, text="Log In", command=self.handle_login,
                            bg="#F2994A", fg="white", font=("Helvetica", 11, "bold"),
                            activebackground="#e68a3f", relief=FLAT, bd=0,
                            width=28, height=1, cursor="hand2", 
                            highlightthickness=0)
        login_button.grid(row=4, column=0, padx=10, pady=(0, 15), ipady=5)
        
        # Apply rounded corners to all widgets
        for widget in [user_frame, pass_frame, login_button]:
            widget.bind("<Map>", lambda e: self.round_widget(e.widget))
            
        self.window.mainloop()

    def round_widget(self, widget):
        # This creates the illusion of rounded corners
        widget.config(highlightbackground="lightgray", highlightthickness=1)
        widget.update_idletasks()
        widget.config(highlightthickness=0)

    def handle_login(self):
        username = self.user_entry.get()
        password = self.password_entry.get()
        if username == "" or password == "":
            messagebox.showwarning("Warning", "Please enter both username and password")
        else:
            messagebox.showinfo("Login", f"Welcome, {username}!")

# Run the GUI
if __name__ == "__main__":
    app = Login()
    app.login_gui()