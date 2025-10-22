from tkinter import *
from tkinter import ttk
from tkinter import messagebox
from PIL import Image, ImageTk  # Needed for logo

class BillingForm:
    def billing_gui(self):
        self.window = Tk()
        self.window.title("Patient Billing - Divekar Hospital")
        self.window.geometry("1440x1024")
        self.window.configure(bg="white")

        # --- Header Bar (Blue with Logo & Title) ---
        header = Frame(self.window, bg="#1A237E", height=60)
        header.pack(fill="x")

        try:
            logo_img = Image.open("./Images/Divekar Hospital Logo Design.png")
            logo_img = logo_img.resize((50, 50))
            self.logo_photo = ImageTk.PhotoImage(logo_img)
            logo_label = Label(header, image=self.logo_photo, bg="#1A237E")
            logo_label.place(x=10, y=5)
        except Exception as e:
            print("Logo not loaded:", e)

        title = Label(header, text="Divekar  Hospital", font=("Times New Roman", 24, "bold"), fg="white", bg="#1A237E")
        title.place(relx=0.5, rely=0.5, anchor="center")

        # --- Main Billing Frame ---
        self.frame = Frame(self.window, bg='white', bd=2, padx=40, pady=40, relief=RIDGE)
        self.frame.place(relx=0.5, rely=0.55, anchor=CENTER)

        Label(self.frame, text="Billing ", fg='#1A237E', bg='white', font=('arial', 20, 'bold')).grid(row=0, columnspan=2, pady=10)

        Label(self.frame, text="Patient Name", bg="white", font=12).grid(row=1, column=0, pady=5, sticky=W)
        self.name_entry = Entry(self.frame, width=40)
        self.name_entry.grid(row=1, column=1, pady=5)

        Label(self.frame, text="Patient ID / Token", bg="white", font=12).grid(row=2, column=0, pady=5, sticky=W)
        self.token_entry = Entry(self.frame, width=40)
        self.token_entry.grid(row=2, column=1, pady=5)

        Label(self.frame, text="Consultation Fee", bg="white", font=12).grid(row=3, column=0, pady=5, sticky=W)
        self.consult_fee_entry = Entry(self.frame, width=40)
        self.consult_fee_entry.grid(row=3, column=1, pady=5)

        Label(self.frame, text="No. of Days (Bed)", bg="white", font=12).grid(row=4, column=0, pady=5, sticky=W)
        self.days_entry = Entry(self.frame, width=40)
        self.days_entry.grid(row=4, column=1, pady=5)

        Label(self.frame, text="Bed Rate per Day", bg="white", font=12).grid(row=5, column=0, pady=5, sticky=W)
        self.bedrate_entry = Entry(self.frame, width=40)
        self.bedrate_entry.grid(row=5, column=1, pady=5)

        Label(self.frame, text="Medicine Charges", bg="white", font=12).grid(row=6, column=0, pady=5, sticky=W)
        self.medicine_entry = Entry(self.frame, width=40)
        self.medicine_entry.grid(row=6, column=1, pady=5)

        Label(self.frame, text="GST (%)", bg="white", font=12).grid(row=7, column=0, pady=5, sticky=W)
        self.gst_entry = Entry(self.frame, width=40)
        self.gst_entry.insert(0, "18")
        self.gst_entry.grid(row=7, column=1, pady=5)

        Label(self.frame, text="Insurance Covered Amount", bg="white", font=12).grid(row=8, column=0, pady=5, sticky=W)
        self.insurance_entry = Entry(self.frame, width=40)
        self.insurance_entry.grid(row=8, column=1, pady=5)

        Label(self.frame, text="Payment Mode", bg="white", font=12).grid(row=9, column=0, pady=5, sticky=W)
        self.pay_mode = StringVar()
        self.mode_menu = ttk.Combobox(self.frame, textvariable=self.pay_mode, state="readonly", width=37)
        self.mode_menu['values'] = ("Cash", "UPI", "Insurance", "Mixed")
        self.mode_menu.grid(row=9, column=1, pady=5)

        Button(self.frame, text="Generate Bill", command=self.handle_submit, bg='#1A237E', fg='white', width=30).grid(row=10, column=0, pady=10, padx=5)
        Button(self.frame, text="Reset", command=self.handle_reset, bg='#1A237E', fg='white', width=30).grid(row=10, column=1, pady=10, padx=5)

        self.window.mainloop()

    def handle_submit(self):
        try:
            name = self.name_entry.get()
            token = self.token_entry.get()
            consult_fee = float(self.consult_fee_entry.get())
            days = int(self.days_entry.get())
            bed_rate = float(self.bedrate_entry.get())
            medicine = float(self.medicine_entry.get())
            gst_percent = float(self.gst_entry.get())
            insurance = float(self.insurance_entry.get())
            mode = self.pay_mode.get()

            total_before_tax = consult_fee + (days * bed_rate) + medicine
            gst = (gst_percent / 100) * total_before_tax
            total_after_tax = total_before_tax + gst
            final_payable = total_after_tax - insurance

            messagebox.showinfo("Bill Generated",
                f"Patient: {name}\nTotal Before Tax: ₹{total_before_tax:.2f}\n"
                f"GST: ₹{gst:.2f}\nTotal After Tax: ₹{total_after_tax:.2f}\n"
                f"Insurance Covered: ₹{insurance:.2f}\nPayable Amount: ₹{final_payable:.2f}\n"
                f"Payment Mode: {mode}"
            )
        except Exception as e:
            messagebox.showerror("Error", f"Please enter valid inputs!\n{e}")

    def handle_reset(self):
        self.name_entry.delete(0, END)
        self.token_entry.delete(0, END)
        self.consult_fee_entry.delete(0, END)
        self.days_entry.delete(0, END)
        self.bedrate_entry.delete(0, END)
        self.medicine_entry.delete(0, END)
        self.gst_entry.delete(0, END)
        self.insurance_entry.delete(0, END)
        self.mode_menu.set("")


billing = BillingForm()
billing.billing_gui()
