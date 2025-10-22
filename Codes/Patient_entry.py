import tkinter as tk
from PIL import Image, ImageTk

class Patient_Entry:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Divekar Hospital - Patient Entry")
        self.root.geometry("1440x1024")
        self.root.configure(bg="white")
        self.root.resizable(True, True)
        self.gui_design()
        self.root.mainloop()

    def gui_design(self):
        self.root.rowconfigure(0, weight=0)
        self.root.rowconfigure(1, weight=1)
        self.root.columnconfigure(0, weight=1)

        header = tk.Frame(self.root, bg="#1A237E")
        header.grid(row=0, column=0, sticky="ew")
        header.columnconfigure(0, weight=0)
        header.columnconfigure(1, weight=1)

        logo_img = Image.open("./Images/chatgpt.webp")
        logo_img = logo_img.resize((40, 40))
        self.logo_photo = ImageTk.PhotoImage(logo_img)
        logo_label = tk.Label(header, image=self.logo_photo, bg="#1A237E")
        logo_label.grid(row=0, column=0, padx=10, pady=10, sticky="w")

        title_label = tk.Label(header, text="Divekar Hospital", fg="white", bg="#1A237E", font=("Helvetica", 24, "bold"))
        title_label.grid(row=0, column=1, sticky="w")

        form_frame = tk.Frame(self.root, bg="white")
        form_frame.grid(row=1, column=0, sticky="nsew", padx=50, pady=50)

        for i in range(4):
            form_frame.columnconfigure(i, weight=1)
        for i in range(7):
            form_frame.rowconfigure(i, weight=1)

        label_font = ("Helvetica", 16)
        entry_font = ("Helvetica", 14)

        entry_style = {"font": entry_font, "bd": 3, "relief": "solid"}

        name_label = tk.Label(form_frame, text="Full Name :", bg="white", anchor="w", font=label_font)
        name_label.grid(row=0, column=0, sticky="w", padx=10, pady=20)
        self.name_entry = tk.Entry(form_frame, **entry_style)
        self.name_entry.grid(row=0, column=1, sticky="ew", padx=10, pady=20)

        appoint_label = tk.Label(form_frame, text="Appointment :", bg="white", anchor="w", font=label_font)
        appoint_label.grid(row=0, column=2, sticky="w", padx=10, pady=20)
        self.appoint_entry = tk.Entry(form_frame, **entry_style)
        self.appoint_entry.grid(row=0, column=3, sticky="ew", padx=10, pady=20)

        contact_label = tk.Label(form_frame, text="Contact No :", bg="white", anchor="w", font=label_font)
        contact_label.grid(row=1, column=0, sticky="w", padx=10, pady=20)
        self.contact_entry = tk.Entry(form_frame, **entry_style)
        self.contact_entry.grid(row=1, column=1, sticky="ew", padx=10, pady=20)

        gender_label = tk.Label(form_frame, text="Gender :", bg="white", anchor="w", font=label_font)
        gender_label.grid(row=1, column=2, sticky="w", padx=10, pady=20)
        self.gender_entry = tk.Entry(form_frame, **entry_style)
        self.gender_entry.grid(row=1, column=3, sticky="ew", padx=10, pady=20)

        symptoms_label = tk.Label(form_frame, text="Symptoms :", bg="white", anchor="w", font=label_font)
        symptoms_label.grid(row=2, column=0, sticky="w", padx=10, pady=20)
        self.symptoms_entry = tk.Entry(form_frame, **entry_style)
        self.symptoms_entry.grid(row=2, column=1, sticky="ew", padx=10, pady=20)

        age_label = tk.Label(form_frame, text="Age :", bg="white", anchor="w", font=label_font)
        age_label.grid(row=2, column=2, sticky="w", padx=10, pady=20)
        self.age_entry = tk.Entry(form_frame, **entry_style)
        self.age_entry.grid(row=2, column=3, sticky="ew", padx=10, pady=20)

        blood_label = tk.Label(form_frame, text="Blood Group :", bg="white", anchor="w", font=label_font)
        blood_label.grid(row=3, column=0, sticky="w", padx=10, pady=20)
        self.blood_entry = tk.Entry(form_frame, **entry_style)
        self.blood_entry.grid(row=3, column=1, sticky="ew", padx=10, pady=20)

        dob_label = tk.Label(form_frame, text="Date of Birth :", bg="white", anchor="w", font=label_font)
        dob_label.grid(row=3, column=2, sticky="w", padx=10, pady=20)
        self.dob_entry = tk.Entry(form_frame, **entry_style)
        self.dob_entry.grid(row=3, column=3, sticky="ew", padx=10, pady=20)

        button_frame = tk.Frame(form_frame, bg="white")
        button_frame.grid(row=4, column=0, columnspan=4, pady=40)

        back_button = tk.Button(button_frame, text="Back", bg="#1A237E", fg="white", font=("Helvetica", 16, "bold"), width=12)
        back_button.pack(side="left", padx=20)

        reset_button = tk.Button(button_frame, text="Reset", bg="#1A237E", fg="white", font=("Helvetica", 16), width=12, command=self.reset_form)
        reset_button.pack(side="left", padx=20)

        add_button = tk.Button(button_frame, text="Add", bg="#1A237E", fg="white", font=("Helvetica", 16), width=12)
        add_button.pack(side="left", padx=20)

    def reset_form(self):
        self.name_entry.delete(0, tk.END)
        self.appoint_entry.delete(0, tk.END)
        self.contact_entry.delete(0, tk.END)
        self.gender_entry.delete(0, tk.END)
        self.symptoms_entry.delete(0, tk.END)
        self.age_entry.delete(0, tk.END)
        self.blood_entry.delete(0, tk.END)
        self.dob_entry.delete(0, tk.END)

Patient_Entry()
