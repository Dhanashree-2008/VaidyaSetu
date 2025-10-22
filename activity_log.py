import tkinter as tk
from tkinter import ttk, messagebox
from tkcalendar import DateEntry
from DBconnect import DBConnection

class ActivityLogUI:
    def __init__(self):
        self.db = DBConnection("localhost", "root", "Dhanu@6790", "hospital")
        self.cursor = self.db.get_cursor()

        self.root = tk.Tk()
        self.root.title("User Activity Log")
        self.root.geometry("950x600")
        self.root.configure(bg="#f0f4f8")

        # Header Label
        header = tk.Label(self.root, text="📝 User Activity Log", font=("Helvetica", 20, "bold"), 
                          bg="#227C9D", fg="white", pady=15)
        header.pack(fill="x")

        self.create_filters()
        self.create_table()
        self.root.mainloop()

    def create_filters(self):
        frame = tk.Frame(self.root, bg="#ffffff", bd=1, relief="raised", padx=15, pady=15)
        frame.pack(fill="x", padx=20, pady=15)

        tk.Label(frame, text="Role:", font=("Arial", 12, "bold"), bg="white").grid(row=0, column=0, padx=5, pady=5)
        self.role_combo = ttk.Combobox(frame, values=["All", "Doctor", "Receptionist"], state="readonly", width=18)
        self.role_combo.grid(row=0, column=1, padx=5, pady=5)
        self.role_combo.current(0)

        tk.Label(frame, text="From Date:", font=("Arial", 12, "bold"), bg="white").grid(row=0, column=2, padx=5, pady=5)
        self.from_date = DateEntry(frame, width=18, background="#227C9D", foreground="white", date_pattern="yyyy-mm-dd")
        self.from_date.grid(row=0, column=3, padx=5, pady=5)

        tk.Label(frame, text="To Date:", font=("Arial", 12, "bold"), bg="white").grid(row=0, column=4, padx=5, pady=5)
        self.to_date = DateEntry(frame, width=18, background="#227C9D", foreground="white", date_pattern="yyyy-mm-dd")
        self.to_date.grid(row=0, column=5, padx=5, pady=5)

        # Search Button with hover effect
        self.search_btn = tk.Button(frame, text="🔍 Search", bg="#e68a3f", fg="white", font=("Arial", 11, "bold"),
                                    relief="flat", cursor="hand2", command=self.load_data)
        self.search_btn.grid(row=0, column=6, padx=10, pady=5)
        self.search_btn.bind("<Enter>", lambda e: self.search_btn.config(bg="#fbbf24"))
        self.search_btn.bind("<Leave>", lambda e: self.search_btn.config(bg="#e68a3f"))

    def create_table(self):
        # Frame with shadow effect
        table_frame = tk.Frame(self.root, bg="#ffffff", bd=1, relief="raised")
        table_frame.pack(fill="both", expand=True, padx=20, pady=10)

        cols = ("ID", "Username", "Role", "Login Time", "Logout Time")
        self.tree = ttk.Treeview(table_frame, columns=cols, show="headings")
        for col in cols:
            self.tree.heading(col, text=col)
            self.tree.column(col, anchor="center", width=160)

        # Scrollbars
        vsb = ttk.Scrollbar(table_frame, orient="vertical", command=self.tree.yview)
        hsb = ttk.Scrollbar(table_frame, orient="horizontal", command=self.tree.xview)
        self.tree.configure(yscroll=vsb.set, xscroll=hsb.set)
        self.tree.grid(row=0, column=0, sticky="nsew")
        vsb.grid(row=0, column=1, sticky="ns")
        hsb.grid(row=1, column=0, sticky="ew")
        table_frame.grid_rowconfigure(0, weight=1)
        table_frame.grid_columnconfigure(0, weight=1)

        # Style for striped rows & hover
        style = ttk.Style()
        style.configure("Treeview", font=("Arial", 10), rowheight=28)
        style.configure("Treeview.Heading", font=("Arial", 11, "bold"), background="#227C9D", foreground="white")
        style.map('Treeview', background=[('selected', '#e68a3f')])

    def load_data(self):
        role = self.role_combo.get()
        from_date = self.from_date.get_date()
        to_date = self.to_date.get_date()

        query = "SELECT id, username, role, login_at, logout_at FROM activity_log WHERE DATE(login_at) BETWEEN %s AND %s"
        params = [from_date, to_date]

        if role != "All":
            query += " AND role=%s"
            params.append(role)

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
            messagebox.showerror("Error", str(e))


# Run
if __name__ == "__main__":
    ActivityLogUI()
