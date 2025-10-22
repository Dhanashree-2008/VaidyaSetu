from tkinter import *
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from datetime import datetime
import os

class BillingForm:
    def billing_gui(self):
        self.window = Tk()
        self.window.title("Patient Billing - Divekar Hospital")
        self.window.geometry("750x850")
        self.window.resizable(False, False)
        self.window.configure(bg="white")

        # Header
        header = Frame(self.window, bg="#227C9D", height=60)
        header.pack(fill="x")

        try:
            logo_img = Image.open("E:/Final_Year_Project/Images/FINAL_LOGO.png")
            logo_img = logo_img.resize((50, 50))
            self.logo_photo = ImageTk.PhotoImage(logo_img)
            logo_label = Label(header, image=self.logo_photo, bg="#227C9D")
            logo_label.place(x=10, y=5)
        except Exception as e:
            print("Logo not loaded:", e)

        title = Label(header, text="VAIDYA SETU", font=("Helvetica", 24, "bold"), fg="white", bg="#227C9D")
        title.place(relx=0.5, rely=0.5, anchor="center")

        # Form Frame
        self.frame = Frame(self.window, bg='white', bd=2, padx=40, pady=40, relief=RIDGE)
        self.frame.place(relx=0.5, rely=0.55, anchor=CENTER)

        Label(self.frame, text="Billing ", fg='#227C9D', bg='white', font=('arial', 20, 'bold')).grid(row=0, columnspan=2, pady=10)

        Label(self.frame, text="Patient Name", bg="white", font=12).grid(row=1, column=0, pady=5, sticky=W)
        self.name_entry = Entry(self.frame, width=40, relief=FLAT, highlightthickness=1, highlightbackground="black")
        self.name_entry.grid(row=1, column=1, pady=5)

        Label(self.frame, text="Phone Number", bg="white", font=12).grid(row=2, column=0, pady=5, sticky=W)
        self.phone_entry = Entry(self.frame, width=40, relief=FLAT, highlightthickness=1, highlightbackground="black")
        self.phone_entry.grid(row=2, column=1, pady=5)

        Label(self.frame, text="Email", bg="white", font=12).grid(row=3, column=0, pady=5, sticky=W)
        self.email_entry = Entry(self.frame, width=40, relief=FLAT, highlightthickness=1, highlightbackground="black")
        self.email_entry.grid(row=3, column=1, pady=5)

        Label(self.frame, text="Patient ID / Token", bg="white", font=12).grid(row=4, column=0, pady=5, sticky=W)
        self.token_entry = Entry(self.frame, width=40, relief=FLAT, highlightthickness=1, highlightbackground="black")
        self.token_entry.grid(row=4, column=1, pady=5)

        Label(self.frame, text="Consultation Fee", bg="white", font=12).grid(row=5, column=0, pady=5, sticky=W)
        self.consult_fee_entry = Entry(self.frame, width=40, relief=FLAT, highlightthickness=1, highlightbackground="black")
        self.consult_fee_entry.grid(row=5, column=1, pady=5)

        Label(self.frame, text="No. of Days (Bed)", bg="white", font=12).grid(row=6, column=0, pady=5, sticky=W)
        self.days_entry = Entry(self.frame,width=40, relief=FLAT, highlightthickness=1, highlightbackground="black")
        self.days_entry.grid(row=6, column=1, pady=5)

        Label(self.frame, text="Bed Rate per Day", bg="white", font=12).grid(row=7, column=0, pady=5, sticky=W)
        self.bedrate_entry = Entry(self.frame, width=40, relief=FLAT, highlightthickness=1, highlightbackground="black")
        self.bedrate_entry.grid(row=7, column=1, pady=5)

        Label(self.frame, text="Medicine Charges", bg="white", font=12).grid(row=8, column=0, pady=5, sticky=W)
        self.medicine_entry = Entry(self.frame, width=40, relief=FLAT, highlightthickness=1, highlightbackground="black")
        self.medicine_entry.grid(row=8, column=1, pady=5)

        Label(self.frame, text="GST (%)", bg="white", font=12).grid(row=9, column=0, pady=5, sticky=W)
        self.gst_entry = Entry(self.frame, width=40, relief=FLAT, highlightthickness=1, highlightbackground="black")
        self.gst_entry.insert(0, "18")
        self.gst_entry.grid(row=9, column=1, pady=5)

        Label(self.frame, text="Insurance Covered Amount", bg="white", font=12).grid(row=10, column=0, pady=5, sticky=W)
        self.insurance_entry = Entry(self.frame, width=40, relief=FLAT, highlightthickness=1, highlightbackground="black")
        self.insurance_entry.grid(row=10, column=1, pady=5)

        Label(self.frame, text="Payment Mode", bg="white", font=12).grid(row=11, column=0, pady=5, sticky=W)
        self.pay_mode = StringVar()
        self.mode_menu = ttk.Combobox(self.frame, textvariable=self.pay_mode, state="readonly", width=37)
        self.mode_menu['values'] = ("Cash", "UPI", "Insurance", "Mixed")
        self.mode_menu.grid(row=11, column=1, pady=5)

        Button(self.frame, text="Generate Bill", command=self.handle_submit, bg='#e68a3f', fg='white', width=30).grid(row=12, column=0, pady=10, padx=5)
        Button(self.frame, text="Reset", command=self.handle_reset, bg='#e68a3f', fg='white', width=30).grid(row=12, column=1, pady=10, padx=5)

        self.window.mainloop()

    def handle_submit(self):
        try:
            name = self.name_entry.get()
            phone = self.phone_entry.get()
            email = self.email_entry.get()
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

            save_folder = datetime.now().strftime("Bills/%Y-%m-%d")
            os.makedirs(save_folder, exist_ok=True)
            pdf_path = os.path.join(save_folder, f"Bill_{token}.pdf")
            c = canvas.Canvas(pdf_path, pagesize=A4)
            width, height = A4

            # Logo with hospital name beside it
            try:
                c.drawImage("C:/Users/Dhanashree/Downloads/WhatsApp Image 2025-07-30 at 11.49.48 PM.jpeg", 50, height - 90, width=50, height=50)
                c.setFont("Helvetica-Bold", 16)
                c.drawString(110, height - 65, "Divekar Hospital")
            except:
                pass

            y = height - 110
            c.setFont("Helvetica-Bold", 16)
            c.drawCentredString(width / 2, y, "VAIDYA SETU - PATIENT BILL")
            y -= 20
            c.setFont("Helvetica", 10)
            from reportlab.lib import colors
            c.setFillColor(colors.HexColor("#4169E1"))
            c.drawString(110, height - 65, "Divekar Hospital")
            c.setFillColor(colors.black) 
            y -= 30

            c.setFont("Helvetica", 12)
            c.drawString(50, y, f"Patient Name: {name}")
            c.drawString(320, y, f"Token: {token}")
            y -= 20
            c.drawString(50, y, f"Phone: {phone}")
            c.drawString(320, y, f"Email: {email}")
            y -= 30

            c.setFont("Helvetica-Bold", 12)
            c.drawString(50, y, "Description")
            c.drawString(250, y, "Qty")
            c.drawString(320, y, "Rate")
            c.drawString(400, y, "Amount")
            y -= 15
            c.line(50, y, width - 50, y)
            y -= 20

            c.setFont("Helvetica", 12)
            c.drawString(50, y, "Consultation Fee")
            c.drawString(250, y, "1")
            c.drawString(320, y, f"{consult_fee:.2f}")
            c.drawString(400, y, f"{consult_fee:.2f}")
            y -= 20

            bed_total = days * bed_rate
            c.drawString(50, y, "Bed Charges")
            c.drawString(250, y, str(days))
            c.drawString(320, y, f"{bed_rate:.2f}")
            c.drawString(400, y, f"{bed_total:.2f}")
            y -= 20

            c.drawString(50, y, "Medicine Charges")
            c.drawString(400, y, f"{medicine:.2f}")
            y -= 30

            c.line(50, y, width - 50, y)
            y -= 20

            c.drawString(320, y, "Subtotal:")
            c.drawString(400, y, f"{total_before_tax:.2f}")
            y -= 20
            c.drawString(320, y, f"GST ({gst_percent}%):")
            c.drawString(400, y, f"{gst:.2f}")
            y -= 20
            c.drawString(320, y, "Insurance:")
            c.drawString(400, y, f"-{insurance:.2f}")
            y -= 20
            c.line(320, y, width - 50, y)
            y -= 20
            c.setFont("Helvetica-Bold", 12)
            c.drawString(320, y, "Total Payable:")
            c.drawString(400, y, f"{final_payable:.2f}")
            y -= 30

            c.setFont("Helvetica", 11)
            c.drawString(50, y, f"Payment Mode: {mode}")
            c.drawString(320, y, f"Date: {datetime.now().strftime('%d/%m/%Y')}")
            y -= 40

            c.save()
            messagebox.showinfo("Bill Generated", f"PDF saved as: {pdf_path}")

        except Exception as e:
            messagebox.showerror("Error", f"Please enter valid inputs!\n\n{e}")

    def handle_reset(self):
        self.name_entry.delete(0, END)
        self.phone_entry.delete(0, END)
        self.email_entry.delete(0, END)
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
