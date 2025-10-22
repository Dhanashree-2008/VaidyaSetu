from tkinter import *
from tkinter import messagebox
from DBconnect import DBConnection

class DoctorSendMessage:
    def __init__(self, doctor_id, doctor_name):
        self.root = Tk()
        self.root.title("Doctor Command Panel | Divekar Hospital")
        self.root.geometry("600x450")
        self.root.config(bg="#E8F1F2")

        # DB Connection
        self.db = DBConnection("localhost", "root", "Dhanu@6790", "hospital")
        self.cursor = self.db.get_cursor()

        self.doctor_id = doctor_id
        self.doctor_name = doctor_name

        self.create_gui()
        self.root.mainloop()

    def create_gui(self):
        # Header
        header_frame = Frame(self.root, bg="#227C9D", height=70)
        header_frame.pack(fill=X)
        Label(header_frame, text="🩺 Doctor Command Panel",
              font=("Georgia", 18, "bold"), fg="white", bg="#227C9D").pack(pady=15)

        # Main Frame
        main_frame = Frame(self.root, bg="white", bd=2, relief="groove")
        main_frame.place(relx=0.5, rely=0.55, anchor="center", width=500, height=320)

        Label(main_frame, text=f"Logged in as: {self.doctor_name}",
              font=("Arial", 10, "italic"), fg="#666", bg="white").pack(pady=(15, 5))

        Label(main_frame, text="Enter your message below:",
              font=("Arial", 12, "bold"), fg="#227C9D", bg="white").pack(pady=(10, 5))

        self.message_box = Text(main_frame, height=7, width=50, font=("Arial", 11),
                                bd=1, relief="solid", wrap=WORD, padx=8, pady=5, bg="#FAFAFA")
        self.message_box.pack(pady=10)

        # Button
        self.send_btn = Button(main_frame, text="Send Message",
                               font=("Arial", 12, "bold"), bg="#227C9D", fg="white",
                               activebackground="#185B7E", activeforeground="white",
                               relief="flat", width=18, height=1, command=self.send_message)
        self.send_btn.pack(pady=10)

        # Hover effect
        self.send_btn.bind("<Enter>", lambda e: self.send_btn.config(bg="#185B7E"))
        self.send_btn.bind("<Leave>", lambda e: self.send_btn.config(bg="#227C9D"))

    def send_message(self):
        message = self.message_box.get("1.0", END).strip()
        if not message:
            messagebox.showwarning("Warning", "Please enter a message before sending.")
            return

        try:
            query = "INSERT INTO doctor_commands (doctor_id, doctor_name, message) VALUES (%s, %s, %s)"
            self.cursor.execute(query, (self.doctor_id, self.doctor_name, message))
            self.db.commit()
            messagebox.showinfo("Success", "Message sent to receptionist successfully!")
            self.message_box.delete("1.0", END)
        except Exception as e:
            messagebox.showerror("Database Error", f"Error while sending message:\n{str(e)}")

if __name__ == "__main__":
    DoctorSendMessage(2, "Dr. Sharma")
