import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import os
from DBconnect import DBConnection  

class Search_Patients:
    def __init__(self, parent=None):
        self.db = DBConnection("localhost", "root", "Dhanu@6790", "hospital")  

        self.window = tk.Toplevel(parent)
        self.window.title("Divekar Hospital - Search Patients")
        self.window.geometry("900x600")
        self.window.configure(bg="#F5F5F5")
        self.window.resizable(False, False)

        self.gui_design()

    def gui_design(self):
        # ========== HEADER ==========
        header = tk.Frame(self.window, bg="#227C9D", height=80)
        header.pack(fill="x")

        # Logo
        
        # Title
        title = tk.Label(header, text="VAIDYA SETU - Search Patients", 
                         font=("Helvetica", 22, "bold"), fg="white", bg="#227C9D")
        title.place(relx=0.5, rely=0.5, anchor="center")

        # Orange strip
        strip = tk.Frame(self.window, bg="#e68a3f", height=6)
        strip.pack(fill="x")

        # Page Title
        page_title = tk.Label(self.window, text="🔍 Patient Search Panel",
                              font=("Georgia", 18, "bold"), fg="#e68a3f", bg="#F5F5F5")
        page_title.pack(pady=(20, 10))

        # ========== FILTER FRAME ==========
        filter_frame = tk.Frame(self.window, bg="white", bd=3, relief="ridge")
        filter_frame.pack(pady=10, padx=20, fill="x")

        # Search by dropdown
        tk.Label(filter_frame, text="Search By:", font=("Arial", 12), bg="white").grid(row=0, column=0, padx=10, pady=10)
        
        self.filter_type = ttk.Combobox(filter_frame, 
                                        values=["Patient ID", "Name", "Date of Admission"], 
                                        state="readonly", width=20, font=("Arial", 11))
        self.filter_type.current(0)
        self.filter_type.grid(row=0, column=1, padx=10, pady=10)

        # Entry box
        self.search_entry = ttk.Entry(filter_frame, width=30, font=("Arial", 11))
        self.search_entry.grid(row=0, column=2, padx=10, pady=10)

        # Search button
        tk.Button(filter_frame, text="Search", font=("Helvetica", 11, "bold"),
                  bg="#e68a3f", fg="white", width=12, relief="flat",
                  command=self.search_patient).grid(row=0, column=3, padx=10, pady=10)

        # Reset button
        tk.Button(filter_frame, text="Reset", font=("Helvetica", 11, "bold"),
                  bg="#227C9D", fg="white", width=12, relief="flat",
                  command=self.reset_search).grid(row=0, column=4, padx=10, pady=10)

        # ========== RESULTS TABLE ==========
        style = ttk.Style()
        style.configure("Treeview", font=("Arial", 11), rowheight=28, background="white", fieldbackground="white")
        style.configure("Treeview.Heading", font=("Arial", 12, "bold"), foreground="#227C9D")

        self.tree = ttk.Treeview(self.window, 
                                 columns=("id", "name", "age", "gender", "contact", "created_at"),
                                 show="headings", height=12)

        self.tree.heading("id", text="Patient ID")
        self.tree.heading("name", text="Name")
        self.tree.heading("age", text="Age")
        self.tree.heading("gender", text="Gender")
        self.tree.heading("contact", text="Contact")
        self.tree.heading("created_at", text="Created At")

        self.tree.column("id", width=100, anchor="center")
        self.tree.column("name", width=180, anchor="w")
        self.tree.column("age", width=80, anchor="center")
        self.tree.column("gender", width=100, anchor="center")
        self.tree.column("contact", width=150, anchor="center")
        self.tree.column("created_at", width=180, anchor="center")

        self.tree.pack(padx=20, pady=15, fill="both", expand=True)

        # Footer
        footer = tk.Label(self.window, text="VaidyaSetu • Est. 2025",
                          font=("Courier New", 11), fg="#227C9D", bg="#F5F5F5")
        footer.pack(side="bottom", pady=10)

    def search_patient(self):
        search_value = self.search_entry.get().strip()
        filter_by = self.filter_type.get()

        if search_value == "":
            messagebox.showwarning("Warning", "Please enter a search value")
            return

        cursor = self.db.get_cursor()
        if not cursor:
            messagebox.showerror("Error", "Database not connected")
            return

        try:
            if filter_by == "Patient ID":
                query = """SELECT patient_id, name, age, gender, contact, created_at
                           FROM patients WHERE patient_id = %s"""
                cursor.execute(query, (search_value,))
            elif filter_by == "Name":
                query = """SELECT patient_id, name, age, gender, contact, created_at 
                           FROM patients WHERE name LIKE %s"""
                cursor.execute(query, (f"%{search_value}%",))
            elif filter_by == "Date of Admission":
                # compare only date part, ignore time
                query = """SELECT patient_id, name, age, gender, contact, created_at
                           FROM patients WHERE DATE(created_at) = %s"""
                cursor.execute(query, (search_value,))  # must enter YYYY-MM-DD

            rows = cursor.fetchall()

            # Clear old results
            for row in self.tree.get_children():
                self.tree.delete(row)

            if rows:
                for row in rows:
                    self.tree.insert("", "end", values=row)
            else:
                messagebox.showinfo("No Results", "No matching patients found.")

        except Exception as e:
            messagebox.showerror("Database Error", str(e))

    def reset_search(self):
        self.search_entry.delete(0, tk.END)
        for row in self.tree.get_children():
            self.tree.delete(row)


# 👇 Run the UI
if __name__ == "__main__":
    root = tk.Tk()
    root.withdraw()   # hide the main root window
    app = Search_Patients(root)
    root.mainloop()
