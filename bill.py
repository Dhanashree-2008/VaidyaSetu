from tkinter import *
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from datetime import datetime
import os
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email.mime.image import MIMEImage
from email import encoders
from DBconnect import DBConnection
import threading
import qrcode  # <-- Added for UPI QR

class BillingForm:
    def billing_gui(self):
        self.window = Tk()
        self.window.title("Patient Billing")
        self.window.geometry("1300x900")
        self.window.configure(bg="#f8fafc")

        # Colors
        self.primary_color = "#227C9D"
        self.secondary_color = "#059669"
        self.accent_color = "#dc2626"
        self.light_bg = "#f8fafc"
        self.card_bg = "#ffffff"
        self.border_color = "#e2e8f0"

        # Header
        header = Frame(self.window, bg=self.primary_color, height=100)
        header.pack(fill="x", pady=(0, 25))

        title_frame = Frame(header, bg=self.primary_color)
        title_frame.pack(expand=True)

        Label(title_frame, text="🏥", font=("Helvetica", 28),
              bg=self.primary_color, fg="white").pack(side=LEFT, padx=(0, 10))
        Label(title_frame, text="VaidyaSetu",
              font=("Helvetica", 24, "bold"), fg="white",
              bg=self.primary_color).pack(side=LEFT)
        Label(title_frame, text="Billing System",
              font=("Helvetica", 18), fg="#dbeafe",
              bg=self.primary_color).pack(side=LEFT, padx=(10, 0))

        # Main Container
        main_container = Frame(self.window, bg=self.light_bg)
        main_container.pack(fill="both", expand=True, padx=40, pady=10)

        # Left Column
        left_column = Frame(main_container, bg=self.light_bg)
        left_column.pack(side=LEFT, fill="both", expand=True, padx=(0, 20))

        # Search Card
        search_card = Frame(left_column, bg=self.card_bg, relief="raised", bd=1)
        search_card.pack(fill="x", pady=(0, 20))
        Label(search_card, text="🔍 Search Patient", font=("Helvetica", 16, "bold"),
              bg=self.card_bg, fg=self.primary_color).pack(anchor=W, padx=20, pady=(15, 10))
        search_input_frame = Frame(search_card, bg=self.card_bg)
        search_input_frame.pack(fill="x", padx=20, pady=(0, 15))
        Label(search_input_frame, text="Patient ID:", font=("Helvetica", 12, "bold"),
              bg=self.card_bg).grid(row=0, column=0, padx=(0, 10), pady=5, sticky=W)
        self.pid_search = Entry(search_input_frame, width=20, font=("Helvetica", 12),
                                relief="solid", bd=1, bg="#f8fafc")
        self.pid_search.grid(row=0, column=1, padx=10, pady=5, sticky=W)
        Button(search_input_frame, text="Fetch Details", bg=self.primary_color, fg="white",
               font=("Helvetica", 11, "bold"), padx=15, command=self.fetch_patient_details,
               relief="raised", bd=0).grid(row=0, column=2, padx=10, pady=5)

        # Patient Info Card
        patient_card = LabelFrame(left_column, text=" 👤 Patient Information ",
                                  font=("Helvetica", 14, "bold"), bg=self.card_bg,
                                  fg=self.primary_color, relief="raised", bd=1)
        patient_card.pack(fill="both", expand=True)
        details_grid = Frame(patient_card, bg=self.card_bg)
        details_grid.pack(fill="both", expand=True, padx=20, pady=15)
        labels_info = [
            ("Patient ID:", "pid_label"),
            ("Full Name:", "name_label"),
            ("Age:", "age_label"),
            ("Gender:", "gender_label"),
            ("Medical Problem:", "problem_label"),
            ("Contact No:", "contact_label"),
            ("Bed No:", "bed_label"),
            ("Admit Date:", "admit_label")
        ]
        self.detail_widgets = {}
        for i, (text, key) in enumerate(labels_info):
            lbl_title = Label(details_grid, text=text, bg=self.card_bg,
                              font=("Helvetica", 11, "bold"), fg="#475569", anchor="w")
            lbl_title.grid(row=i, column=0, sticky=W, padx=(0, 15), pady=8)
            value_bg = "#f8fafc" if i % 2 == 0 else "#ffffff"
            lbl_value = Label(details_grid, text="—", bg=value_bg, width=25,
                              anchor="w", relief="solid", bd=1, padx=10,
                              font=("Helvetica", 11), fg="#1e293b")
            lbl_value.grid(row=i, column=1, sticky=W+E, padx=(0, 0), pady=8)
            self.detail_widgets[key] = lbl_value

        # Right Column
        right_column = Frame(main_container, bg=self.light_bg)
        right_column.pack(side=RIGHT, fill="both", expand=True)

        # Billing Card
        billing_card = LabelFrame(right_column, text=" 💰 Billing Details ",
                                 font=("Helvetica", 14, "bold"), bg=self.card_bg,
                                 fg=self.primary_color, relief="raised", bd=1)
        billing_card.pack(fill="both", expand=True, pady=(0, 20))
        billing_content = Frame(billing_card, bg=self.card_bg)
        billing_content.pack(fill="both", expand=True, padx=20, pady=15)
        billing_fields = [
            ("Consultation Fee (₹):", "consult_entry"),
            ("No. of Days:", "days_entry"),
            ("Bed Rate/Day (₹):", "bedrate_entry"),
            ("Medicine Charges (₹):", "medicine_entry"),
            ("Insurance Amount (₹):", "insurance_entry"),
            ("GST (%):", "gst_entry")
        ]
        self.billing_widgets = {}
        for i, (label_text, key) in enumerate(billing_fields):
            lbl = Label(billing_content, text=label_text, bg=self.card_bg,
                        font=("Helvetica", 11, "bold"), fg="#475569", anchor="w")
            lbl.grid(row=i, column=0, sticky=W, padx=(0, 15), pady=8)
            ent = Entry(billing_content, width=20, font=("Helvetica", 11),
                        relief="solid", bd=1, bg="#f8fafc", justify=RIGHT)
            ent.grid(row=i, column=1, sticky=W+E, pady=8, ipady=4)
            if key == "gst_entry":
                ent.insert(0, "18")
                ent.config(fg="#dc2626", font=("Helvetica", 11, "bold"))
            self.billing_widgets[key] = ent

        # Email Entry
        Label(billing_content, text="Patient Email:", bg=self.card_bg,
              font=("Helvetica", 11, "bold"), fg="#475569", anchor="w").grid(
            row=len(billing_fields), column=0, sticky=W, padx=(0, 15), pady=8)
        self.email_entry = Entry(billing_content, width=25, font=("Helvetica", 11),
                                 relief="solid", bd=1, bg="#f8fafc")
        self.email_entry.grid(row=len(billing_fields), column=1, sticky=W+E, pady=8, ipady=4)

        # Action Buttons
        actions_card = Frame(right_column, bg=self.card_bg, relief="raised", bd=1)
        actions_card.pack(fill="x", pady=(0, 15))
        btn_frame = Frame(actions_card, bg=self.card_bg)
        btn_frame.pack(pady=20)
        Button(btn_frame, text="📊 Calculate Total", bg="#f59e0b", fg="white",
               font=("Helvetica", 12, "bold"), padx=25, pady=10,
               command=self.calculate_total, relief="raised", bd=0).grid(
            row=0, column=0, padx=8)
        Button(btn_frame, text="🧾 Generate Bill", bg=self.secondary_color, fg="white",
               font=("Helvetica", 12, "bold"), padx=25, pady=10,
               command=lambda: threading.Thread(target=self.handle_submit).start(),
               relief="raised", bd=0).grid(
            row=0, column=1, padx=8)
        Button(btn_frame, text="🔄 Reset Form", bg="#64748b", fg="white",
               font=("Helvetica", 12, "bold"), padx=25, pady=10,
               command=self.handle_reset, relief="raised", bd=0).grid(
            row=0, column=2, padx=8)

        # Payment Status UI
        self.payment_card = LabelFrame(right_column, text=" 💳 Payment Status ",
                                       font=("Helvetica", 14, "bold"), bg=self.card_bg,
                                       fg=self.primary_color, relief="raised", bd=1)
        payment_content = Frame(self.payment_card, bg=self.card_bg)
        payment_content.pack(fill="both", padx=20, pady=15)
        Label(payment_content, text="Current Status:", bg=self.card_bg,
              font=("Helvetica", 11, "bold"), fg="#475569").pack(anchor=W)
        self.payment_var = StringVar()
        self.payment_cb = ttk.Combobox(payment_content, textvariable=self.payment_var,
                                       state="readonly", values=("Pending", "Paid"),
                                       width=18, font=("Helvetica", 11))
        self.payment_cb.current(0)
        self.payment_cb.pack(pady=(5, 15), fill="x")
        Button(payment_content, text="Update Payment Status", bg=self.primary_color, fg="white",
               font=("Helvetica", 11, "bold"), pady=8, command=self.update_payment_status,
               relief="raised", bd=0).pack(fill="x")

        # Status Bar
        status_frame = Frame(self.window, bg=self.primary_color, height=40)
        status_frame.pack(side=BOTTOM, fill=X)
        self.status_bar = Label(status_frame, text="Ready • Enter Patient ID to begin",
                                bg=self.primary_color, fg="#dbeafe", anchor=W,
                                font=("Helvetica", 10))
        self.status_bar.pack(side=LEFT, padx=20)
        Label(status_frame, text="Billing",
              bg=self.primary_color, fg="#dbeafe", anchor=E,
              font=("Helvetica", 9)).pack(side=RIGHT, padx=20)

        self.window.mainloop()

    # --- FETCH PATIENT DETAILS ---
    def fetch_patient_details(self):
        pid = self.pid_search.get().strip()
        if not pid:
            messagebox.showwarning("Input Required", "Please enter a Patient ID to search.")
            return
        try:
            db = DBConnection("localhost", "root", "Dhanu@6790", "hospital")
            cur = db.get_cursor()
            cur.execute("""SELECT p.patient_id, p.name, p.age, p.gender, p.problem, p.contact,
                           a.bed_no, a.admitted_at
                           FROM patients p
                           LEFT JOIN patient_admitted a ON p.patient_id=a.patient_id
                           WHERE p.patient_id=%s""", (pid,))
            res = cur.fetchone()
            if res:
                pid, name, age, gender, problem, contact, bed, admit = res
                self.detail_widgets["pid_label"].config(text=pid)
                self.detail_widgets["name_label"].config(text=name)
                self.detail_widgets["age_label"].config(text=age)
                self.detail_widgets["gender_label"].config(text=gender)
                self.detail_widgets["problem_label"].config(text=problem)
                self.detail_widgets["contact_label"].config(text=contact)
                self.detail_widgets["bed_label"].config(text=bed if bed else "N/A")
                self.detail_widgets["admit_label"].config(text=str(admit) if admit else "N/A")
                self.status_bar.config(text=f"✅ Loaded details for {name} (ID: {pid})")
                messagebox.showinfo("Success", f"Patient details loaded successfully!\nName: {name}\nProblem: {problem}")
            else:
                messagebox.showinfo("Not Found", "No patient found with the provided ID.")
                self.status_bar.config(text="❌ Patient not found")
        except Exception as e:
            messagebox.showerror("Database Error", f"Unable to fetch patient details:\n{str(e)}")
            self.status_bar.config(text="❌ Error fetching patient details")

    # --- CALCULATE TOTAL ---
    def calculate_total(self):
        try:
            consult = float(self.billing_widgets["consult_entry"].get() or 0)
            days = int(self.billing_widgets["days_entry"].get() or 0)
            bed_rate = float(self.billing_widgets["bedrate_entry"].get() or 0)
            med = float(self.billing_widgets["medicine_entry"].get() or 0)
            gst = float(self.billing_widgets["gst_entry"].get() or 0)
            insurance = float(self.billing_widgets["insurance_entry"].get() or 0)
            subtotal = consult + (days*bed_rate) + med
            gst_amt = subtotal * (gst/100)
            total_amount = subtotal + gst_amt - insurance
            summary = f"""📊 BILL BREAKDOWN:

Consultation Fee: ₹{consult:,.2f}
Room Charges:     ₹{days*bed_rate:,.2f}
Medicine Charges: ₹{med:,.2f}
Subtotal:        ₹{subtotal:,.2f}
GST ({gst}%):      ₹{gst_amt:,.2f}
Insurance:       ₹{insurance:,.2f}
🟢 FINAL PAYABLE: ₹{total_amount:,.2f}"""
            messagebox.showinfo("Bill Calculation", summary)
            self.status_bar.config(text=f"💰 Calculated total: ₹{total_amount:,.2f}")
        except ValueError:
            messagebox.showerror("Input Error", "Please enter valid numeric values in all fields!")
            self.status_bar.config(text="❌ Error: Check input values")

    # --- GENERATE UPI QR ---
    def generate_upi_qr_image(self, pid, name, total_amount):
        try:
            upi_id = "9082765057@fam"  # Your UPI ID
            payee_name = "Divekar Hospital"
            note = f"Bill Payment for {name}"
            upi_link = f"upi://pay?pa={upi_id}&pn={payee_name}&am={total_amount:.2f}&cu=INR&tn={note}"

            qr = qrcode.QRCode(version=1, box_size=10, border=5)
            qr.add_data(upi_link)
            qr.make(fit=True)
            img = qr.make_image(fill_color="black", back_color="white")
            qr_folder = "Bills/QRs"
            os.makedirs(qr_folder, exist_ok=True)
            qr_path = os.path.join(qr_folder, f"QR_{pid}.png")
            img.save(qr_path)
            return qr_path
        except Exception as e:
            messagebox.showerror("QR Generation Error", str(e))
            return None

    # --- GENERATE BILL & SEND EMAIL ---
    def handle_submit(self):
        email = self.email_entry.get().strip()
        if not email:
            self.window.after(0, lambda: messagebox.showwarning("Email Required", "Please enter patient's email address before generating bill."))
            return
        if self.detail_widgets["pid_label"].cget("text") == "—":
            self.window.after(0, lambda: messagebox.showwarning("No Patient", "Please fetch patient details first."))
            return
        try:
            pid = self.detail_widgets["pid_label"].cget("text")
            name = self.detail_widgets["name_label"].cget("text")
            consult = float(self.billing_widgets["consult_entry"].get() or 0)
            days = int(self.billing_widgets["days_entry"].get() or 0)
            bed_rate = float(self.billing_widgets["bedrate_entry"].get() or 0)
            medicine = float(self.billing_widgets["medicine_entry"].get() or 0)
            insurance = float(self.billing_widgets["insurance_entry"].get() or 0)
            gst = float(self.billing_widgets["gst_entry"].get() or 0)
            contact = self.detail_widgets["contact_label"].cget("text")
            bed_no = self.detail_widgets["bed_label"].cget("text")

            folder = "Bills"
            os.makedirs(folder, exist_ok=True)
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            pdf_file = os.path.join(folder, f"Bill_{pid}_{timestamp}.pdf")

            # --- PDF generation ---
            c = canvas.Canvas(pdf_file, pagesize=A4)
            width, height = A4

            # Header
            try:
                c.drawImage("./Images/Divekar Hospital Logo Design.png", 50, height - 90, width=50, height=50)
                c.setFont("Helvetica-Bold", 20)
                c.setFillColor(colors.HexColor("#263275"))
                text = "Divekar Hospital"
                text_width = c.stringWidth(text, "Helvetica-Bold", 20)
                c.drawString((width - text_width) / 2, height - 70, text)
                c.setFillColor(colors.black)
            except:
                pass

            y = height - 110
            c.setFont("Helvetica-Bold", 16)
            c.drawCentredString(width / 2, y, "VAIDYA SETU - PATIENT BILL")
            y -= 30

            c.setFont("Helvetica", 12)
            c.drawString(50, y, f"Patient Name: {name}")
            c.drawString(320, y, f"Token: {pid}")
            y -= 20
            c.drawString(50, y, f"Phone: {contact}")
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
            c.drawString(320, y, f"{consult:.2f}")
            c.drawString(400, y, f"{consult:.2f}")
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
            subtotal = consult + bed_total + medicine
            gst_amt = subtotal * gst / 100
            final_amount = subtotal + gst_amt - insurance
            c.drawString(50, y, f"Subtotal: ₹{subtotal:.2f}")
            y -= 20
            c.drawString(50, y, f"GST ({gst}%): ₹{gst_amt:.2f}")
            y -= 20
            c.drawString(50, y, f"Insurance: ₹{insurance:.2f}")
            y -= 20
            c.drawString(50, y, f"Total Payable: ₹{final_amount:.2f}")
            y -= 40

            # --- Add UPI QR ---
            qr_path = self.generate_upi_qr_image(pid, name, final_amount)
            if qr_path:
                c.drawImage(qr_path, width - 200, 50, width=150, height=150)
                c.setFont("Helvetica-Bold", 10)
                c.drawString(width - 200, 40, "Scan to Pay via UPI")

            c.save()

            # --- UPDATE DATABASE ---
            try:
                db = DBConnection("localhost", "root", "Dhanu@6790", "hospital")
                cur = db.get_cursor()
                cur.execute("UPDATE patient_admitted SET discharge_date=%s WHERE patient_id=%s AND discharge_date IS NULL",
                            (datetime.now(), pid))
                if bed_no and bed_no != "N/A":
                    cur.execute("""UPDATE beds SET patient_name=NULL, age=NULL, disease=NULL, status='Available'
                                   WHERE bed_no=%s""", (bed_no,))
                db.commit()
                self.status_bar.config(text=f"✅ Patient {name} discharged and bed {bed_no} is now available")
            except Exception as db_err:
                self.window.after(0, lambda: messagebox.showerror("Database Error", f"Discharge update failed:\n{str(db_err)}"))

            # Show Payment UI
            self.window.after(0, lambda: messagebox.showinfo("Bill Generated", f"PDF saved as: {pdf_file}"))
            self.window.after(0, lambda: self.payment_card.pack(fill="x", pady=15))

            # Send Email in background (pass final_amount so email link uses correct amount)
            threading.Thread(target=self.send_email, args=(email, pdf_file, qr_path, final_amount)).start()

        except Exception as e:
            self.window.after(0, lambda: messagebox.showerror("Error", f"Failed to generate bill:\n{str(e)}"))
            self.window.after(0, lambda: self.status_bar.config(text="❌ Error generating bill"))

    # --- EMAIL SENDING (modified to embed clickable QR image) ---
    # --- EMAIL SENDING (QR clickable version) ---
    def send_email(self, recipient, pdf_file, qr_file=None, final_amount=0):
        try:
            fromaddr = "dhanashreekhambal08@gmail.com"
            password = "fclj trni nktu yhoy"
        
        # Build UPI link using final_amount
            upi_id = "9082765057@fam"
            payee_name = "Divekar Hospital"
            note = "Bill Payment"
        
        # URL encode basic parts: spaces replaced with %20
            upi_link = f"upi://pay?pa={upi_id}&pn={payee_name.replace(' ', '%20')}&am={final_amount:.2f}&cu=INR&tn={note.replace(' ', '%20')}"
        
        # Build HTML body with clickable QR image
            email_body = f"""
            <html>
            <body style="font-family: Arial, sans-serif; color:#222;">
                <p>Dear Patient,</p>
                <p>Please find attached your billing PDF.</p>
                <p>You can complete your payment by scanning or tapping the QR below (open this email on your phone and tap the image):</p>
                <p>
                <a href="{upi_link}">
                    <img src="cid:qr_code" alt="UPI QR" style="width:200px;height:200px;border:1px solid #ccc;"/>
                </a>
                </p>
                <p>Or directly tap this link (on your phone):<br>
                <a href="{upi_link}">{upi_link}</a></p>
                <br>
                <p>Thank you,<br><b>Divekar Hospital</b></p>
            </body>
            </html>
            """
        
            msg = MIMEMultipart()
            msg["From"] = fromaddr
            msg["To"] = recipient
            msg["Subject"] = "Divekar Hospital - Patient Bill"
            msg.attach(MIMEText(email_body, "html"))
        
        # Attach inline QR image (so it appears in email body)
            if qr_file and os.path.exists(qr_file):
                with open(qr_file, "rb") as f:
                    img_data = f.read()
                mime_img = MIMEImage(img_data, _subtype="png")
                mime_img.add_header("Content-ID", "<qr_code>")
                mime_img.add_header("Content-Disposition", "inline", filename=os.path.basename(qr_file))
                msg.attach(mime_img)
        
        # Attach PDF
            with open(pdf_file, "rb") as f:
                part = MIMEBase("application", "octet-stream")
                part.set_payload(f.read())
            encoders.encode_base64(part)
            part.add_header("Content-Disposition", f"attachment; filename= {os.path.basename(pdf_file)}")
            msg.attach(part)
        
        # Send email
            server = smtplib.SMTP("smtp.gmail.com", 587)
            server.starttls()
            server.login(fromaddr, password)
            server.send_message(msg)
            server.quit()
        
            self.status_bar.config(text=f"✅ Email sent to {recipient}")
        except Exception as e:
            self.window.after(0, lambda: messagebox.showerror("Email Error", f"Failed to send email:\n{str(e)}"))
            self.status_bar.config(text="❌ Error sending email")

    # --- UPDATE PAYMENT STATUS ---
    def update_payment_status(self):
        status = self.payment_var.get()
        pid = self.detail_widgets["pid_label"].cget("text")
        try:
            db = DBConnection("localhost", "root", "Dhanu@6790", "hospital")
            cur = db.get_cursor()
            cur.execute("UPDATE billing SET payment_status=%s WHERE patient_id=%s",
                        (status, pid))
            db.commit()
            self.status_bar.config(text=f"💵 Payment status updated to {status}")
            messagebox.showinfo("Success", f"Payment status updated to {status}")
        except Exception as e:
            messagebox.showerror("Database Error", f"Failed to update payment status:\n{str(e)}")
            self.status_bar.config(text="❌ Error updating payment status")

    # --- RESET FORM ---
    def handle_reset(self):
        self.pid_search.delete(0, END)
        self.email_entry.delete(0, END)
        for key in self.detail_widgets:
            self.detail_widgets[key].config(text="—")
        for key in self.billing_widgets:
            self.billing_widgets[key].delete(0, END)
        self.billing_widgets["gst_entry"].insert(0, "18")
        self.payment_card.pack_forget()
        self.status_bar.config(text="Ready • Enter Patient ID to begin")

# Run the Billing Form
'''if __name__ == "__main__":
    app = BillingForm()
    app.billing_gui()
'''