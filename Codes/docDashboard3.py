from tkinter import *
from tkinter.ttk import Treeview  # Import Treeview here
from PIL import Image, ImageTk
from tkinter import FLAT

# Create root window
root = Tk()
root.title("Doctor Dashboard | Divekar Hospital")
root.geometry("1440x1024")
root.configure(bg="#f5f5f5")

# Sidebar (only this is wider)
sidebar_width = 200
sidebar = Frame(root, bg="#227C9D", width=sidebar_width)
sidebar.pack(side="left", fill="y")
sidebar.pack_propagate(False)  # Prevents resizing to content

# Load and add logo under text
logo_img = Image.open("./Images/FINAL_LOGO.png")
logo_img = logo_img.resize((100, 100))
logo_tk = ImageTk.PhotoImage(logo_img)

logo_label = Label(sidebar, image=logo_tk, bg="#227C9D")
logo_label.pack(pady=20)

# Main Area (rest of UI stays same width)
main = Frame(root, bg="#f5f5f5", padx=20, pady=20)
main.pack(side="left", fill="both", expand=True)

# Top bar
topbar = Frame(main, bg="#f5f5f5")
topbar.pack(fill="x", pady=(0, 20))

breadcrumb = Label(topbar, text="Doctor Dashboard | Divekar Hospital",
                   font=("Arial", 10), bg="#f5f5f5", fg="#444")
breadcrumb.pack(side="left")

profile_icon = Button(topbar, text="\U0001F464", font=("Arial", 14), bg="#f5f5f5", relief=FLAT)
profile_icon.pack(side="right")

# Cards Row
cards_row = Frame(main, bg="#f5f5f5")
cards_row.pack(fill="x", pady=(0, 20))

# Card 1: Patient Appointment
card1 = Frame(cards_row, bg="white", bd=1, relief="solid", padx=15, pady=15)
card1.pack(side="left", expand=True, padx=10, fill="both")

label1 = Label(card1, text="Patient Appointment", font=("Arial", 12, "bold"), bg="white")
label1.pack(anchor="w")

entry1 = Entry(card1, width=30, relief=FLAT, highlightthickness=1, highlightbackground="black")
entry1.pack(anchor="w")
entry1.insert(0, "Enter patient name...")

btn1 = Button(card1, text="Search Patient", bg="#e68a3f", fg="white", relief="flat", padx=10)
btn1.pack(pady=(10, 5), anchor="w")

# Card 2: Patient Medical History
card2 = Frame(cards_row, bg="white", bd=1, relief="solid", padx=15, pady=15)
card2.pack(side="left", expand=True, padx=10, fill="both")

label2 = Label(card2, text="Patient Medical History", font=("Arial", 12, "bold"), bg="white")
label2.pack(anchor="w")

entry2 = Entry(card2, width=30, relief=FLAT, highlightthickness=1, highlightbackground="black")
entry2.pack(anchor="w")
entry2.insert(0, "Enter patient name...")

btn2 = Button(card2, text="Search Patient", bg="#e68a3f", fg="white", relief="flat", padx=10)
btn2.pack(pady=(10, 5), anchor="w")

# Bottom Section
bottom_frame = Frame(main, bg="#f5f5f5")
bottom_frame.pack(fill="both", expand=True)

# Nurse Shift Table
table_card = Frame(bottom_frame, bg="white", bd=1, relief="solid", padx=10, pady=10)
table_card.pack(side="left", expand=True, fill="both", padx=(0, 10))

table_label = Label(table_card, text="Nurse Day/Night shift", font=("Arial", 12, "bold"), bg="white")
table_label.pack(anchor="w", pady=(0, 10))

columns = ("Name", "Day Shift", "Night Shift")
tree = Treeview(table_card, columns=columns, show="headings", height=5)

for col in columns:
    tree.heading(col, text=col)
    tree.column(col, width=100)

tree.insert("", "end", values=("—", "—", "—"))
tree.pack(fill="both", expand=True)

# Bed Occupied Section
bed_card = Frame(bottom_frame, bg="white", bd=1, relief="solid", padx=10, pady=10, width=200)
bed_card.pack(side="left", fill="y")

bed_label = Label(bed_card, text="Bed Occupied", font=("Arial", 12, "bold"), bg="white")
bed_label.pack(anchor="w", pady=(0, 10))

bed_entry = Entry(bed_card, width=25, relief=FLAT, highlightthickness=1, highlightbackground="black")
bed_entry.pack(pady=5)
bed_entry.insert(0, "Search for Beds")

# Rename the second button to avoid conflict
btn_bed_search = Button(bed_card, text="Search Bed", bg="#e68a3f", fg="white", relief="flat", padx=10)
btn_bed_search.pack(pady=(10, 5), anchor="w")

root.mainloop()
