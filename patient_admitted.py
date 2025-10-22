import tkinter as tk
from tkinter import ttk, messagebox
from tkcalendar import DateEntry
from DBconnect import DBConnection

class PatientAdmittedUI:
    def __init__(self):
        # Database connection
        self.db = DBConnection("localhost", "root", "Dhanu@6790", "hospital")
        self.cursor = self.db.get_cursor()

        # Main window
        self.root = tk.Tk()
        self.root.title("🏥 Patient Admitted Records")
        self.root.geometry("1000x600")
        self.root.configure(bg="#f0f4f8")

        # Header
        header = tk.Label(
            self.root, text="🏥 Patient Admitted Records",
            font=("Helvetica", 20, "bold"), bg="#227C9D", fg="white", pady=15
        )
        header.pack(fill="x")

        self.create_filters()
        self.create_table()
        self.root.mainloop()

    def create_filters(self):
        """Top filter section"""
        filter_frame = tk.Frame(self.root, bg="white", bd=1, relief="raised", padx=15, pady=15)
        filter_frame.pack(fill="x", padx=20, pady=15)

        # Patient ID filter
        tk.Label(filter_frame, text="Patient ID:", font=("Arial", 12, "bold"), bg="white").grid(row=0, column=0, padx=5, pady=5)
        self.patient_id_entry = tk.Entry(filter_frame, width=20, font=("Arial", 11))
        self.patient_id_entry.grid(row=0, column=1, padx=5, pady=5)

        # Bed No filter
        tk.Label(filter_frame, text="Bed No:", font=("Arial", 12, "bold"), bg="white").grid(row=0, column=2, padx=5, pady=5)
        self.bed_no_entry = tk.Entry(filter_frame, width=20, font=("Arial", 11))
        self.bed_no_entry.grid(row=0, column=3, padx=5, pady=5)

        # From / To Date filters
        tk.Label(filter_frame, text="From Date:", font=("Arial", 12, "bold"), bg="white").grid(row=1, column=0, padx=5, pady=5)
        self.from_date = DateEntry(filter_frame, width=18, background="#227C9D", foreground="white", date_pattern="yyyy-mm-dd")
        self.from_date.grid(row=1, column=1, padx=5, pady=5)

        tk.Label(filter_frame, text="To Date:", font=("Arial", 12, "bold"), bg="white").grid(row=1, column=2, padx=5, pady=5)
        self.to_date = DateEntry(filter_frame, width=18, background="#227C9D", foreground="white", date_pattern="yyyy-mm-dd")
        self.to_date.grid(row=1, column=3, padx=5, pady=5)

        # Search Button with hover effect
        self.search_btn = tk.Button(
            filter_frame, text="🔍 Search", bg="#e68a3f", fg="white",
            font=("Arial", 11, "bold"), relief="flat", cursor="hand2", command=self.load_data
        )
        self.search_btn.grid(row=0, column=4, rowspan=2, padx=20, pady=5)
        self.search_btn.bind("<Enter>", lambda e: self.search_btn.config(bg="#fbbf24"))
        self.search_btn.bind("<Leave>", lambda e: self.search_btn.config(bg="#e68a3f"))

    def create_table(self):
        """Table section"""
        table_frame = tk.Frame(self.root, bg="#ffffff", bd=1, relief="raised")
        table_frame.pack(fill="both", expand=True, padx=20, pady=10)

        cols = ("ID", "Patient ID", "Bed No", "Token No", "Admitted At", "Discharge Date")
        self.tree = ttk.Treeview(table_frame, columns=cols, show="headings")

        for col in cols:
            self.tree.heading(col, text=col)
            self.tree.column(col, anchor="center", width=150)

        # Scrollbars
        vsb = ttk.Scrollbar(table_frame, orient="vertical", command=self.tree.yview)
        hsb = ttk.Scrollbar(table_frame, orient="horizontal", command=self.tree.xview)
        self.tree.configure(yscroll=vsb.set, xscroll=hsb.set)
        self.tree.grid(row=0, column=0, sticky="nsew")
        vsb.grid(row=0, column=1, sticky="ns")
        hsb.grid(row=1, column=0, sticky="ew")

        table_frame.grid_rowconfigure(0, weight=1)
        table_frame.grid_columnconfigure(0, weight=1)

        # Treeview style
        style = ttk.Style()
        style.configure("Treeview", font=("Arial", 10), rowheight=28)
        style.configure("Treeview.Heading", font=("Arial", 11, "bold"), background="#227C9D", foreground="white")
        style.map('Treeview', background=[('selected', '#e68a3f')])

    def load_data(self):
        """Fetch and display patient admitted records"""
        pid = self.patient_id_entry.get().strip()
        bed_no = self.bed_no_entry.get().strip()
        from_date = self.from_date.get_date()
        to_date = self.to_date.get_date()

        query = """
            SELECT id, patient_id, bed_no, token_no, admitted_at, discharge_date 
            FROM patient_admitted 
            WHERE DATE(admitted_at) BETWEEN %s AND %s
        """
        params = [from_date, to_date]

        if pid:
            query += " AND patient_id=%s"
            params.append(pid)
        if bed_no:
            query += " AND bed_no=%s"
            params.append(bed_no)

        try:
            self.cursor.execute(query, tuple(params))
            rows = self.cursor.fetchall()
            self.tree.delete(*self.tree.get_children())

            for i, row in enumerate(rows):
                tag = "oddrow" if i % 2 == 0 else "evenrow"
                self.tree.insert("", "end", values=row, tags=(tag,))

            self.tree.tag_configure("oddrow", background="#f9fafb")
            self.tree.tag_configure("evenrow", background="#ffffff")

        except Exception as e:
            messagebox.showerror("Error", f"Database Error:\n{e}")


# Run
'''
if __name__ == "__main__":
    PatientAdmittedUI()
'''