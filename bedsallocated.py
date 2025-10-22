from DBconnect import DBConnection
from tkinter import *
from tkinter.ttk import Treeview, Style
from PIL import Image, ImageTk
import time

class DoctorBedView:
    def __init__(self):
        self.root = Tk()
        self.root.title("Doctor Dashboard | Bed Allocation")
        self.root.geometry("1440x900")
        self.root.configure(bg="#f5f5f5")

        self.db = DBConnection("localhost", "root", "Dhanu@6790", "hospital")
        self.cursor = self.db.get_cursor()

        self.setup_styles()
        self.gui_design()
        self.auto_refresh()
        self.root.mainloop()

    def setup_styles(self):
        style = Style()
        style.theme_use('clam')
        
        # Configure modern Treeview with your color theme
        style.configure("Custom.Treeview",
                        background="white",
                        foreground="#227C9D",
                        fieldbackground="white",
                        borderwidth=1,
                        relief="solid",
                        font=("Arial", 10))
        
        style.configure("Custom.Treeview.Heading",
                        background="#227C9D",
                        foreground="white",
                        relief="flat",
                        font=("Arial", 11, "bold"))
        
        style.map("Custom.Treeview.Heading",
                 background=[('active', '#1a6a8a')])

    def gui_design(self):
        main_container = Frame(self.root, bg="#f5f5f5")
        main_container.pack(fill="both", expand=True, padx=20, pady=20)

        sidebar = Frame(main_container, bg="#227C9D", width=220, relief="raised", bd=2)
        sidebar.pack(side="left", fill="y")
        sidebar.pack_propagate(False)

        logo_frame = Frame(sidebar, bg="#227C9D", height=120)
        logo_frame.pack(fill="x", pady=(0, 30))
        logo_frame.pack_propagate(False)

        try:
            logo_img = Image.open("./Images/FINAL_LOGO.png").resize((80, 80))
            self.logo_tk = ImageTk.PhotoImage(logo_img)
            logo_label = Label(logo_frame, image=self.logo_tk, bg="#227C9D")
            logo_label.pack(pady=20)
        except:
            logo_label = Label(logo_frame, text="VAIDYA SETU", font=("Arial", 14, "bold"),
                  bg="#227C9D", fg="white")
            logo_label.pack(pady=30)

        main = Frame(main_container, bg="#f5f5f5")
        main.pack(side="left", fill="both", expand=True, padx=(20, 0))

        header_frame = Frame(main, bg="#f5f5f5", pady=20)
        header_frame.pack(fill="x", pady=(0, 20))

        title_label = Label(header_frame, 
                           text="🛏️Bed Occupancy",
                           font=("Georgia", 18, "bold"), 
                           fg="#227C9D", 
                           bg="#f5f5f5")
        title_label.pack(anchor="w")

        subtitle_label = Label(header_frame,
                              text="Real-time monitoring of bed allocation and patient status",
                              font=("Arial", 11),
                              fg="#666666",
                              bg="#f5f5f5")
        subtitle_label.pack(anchor="w", pady=(5, 0))

        table_frame = Frame(main, bg="white", bd=2, relief="solid", 
                           highlightbackground="#e0e0e0", highlightthickness=1)
        table_frame.pack(fill="both", expand=True)

        table_header = Frame(table_frame, bg="#227C9D", height=50)
        table_header.pack(fill="x")
        table_header.pack_propagate(False)

        header_label = Label(table_header, 
                            text="Bed Allocation Details",
                            font=("Arial", 13, "bold"),
                            fg="white",
                            bg="#227C9D")
        header_label.pack(side="left", padx=15, pady=15)

        table_container = Frame(table_frame, bg="white")
        table_container.pack(fill="both", expand=True, padx=10, pady=10)

        scrollbar = Scrollbar(table_container)
        scrollbar.pack(side="right", fill="y")

        columns = ("Bed No", "Patient Name", "Age", "Disease", "Status")
        self.tree = Treeview(table_container, 
                            columns=columns, 
                            show="headings", 
                            height=15,
                            style="Custom.Treeview",
                            yscrollcommand=scrollbar.set)

        column_configs = [
            ("Bed No", 100),
            ("Patient Name", 200),
            ("Age", 80),
            ("Disease", 250),
            ("Status", 120)
        ]

        for col, width in column_configs:
            self.tree.heading(col, text=col, anchor="center")
            self.tree.column(col, width=width, anchor="center")

        scrollbar.config(command=self.tree.yview)
        self.tree.pack(fill="both", expand=True)

        self.tree.bind("<Motion>", self.on_tree_hover)
        self.tree.bind("<Leave>", self.on_tree_leave)
        self.tree.bind("<<TreeviewSelect>>", self.on_tree_select)

        self.create_status_bar(main)

    def create_status_bar(self, parent):
        status_frame = Frame(parent, bg="#227C9D", height=30)
        status_frame.pack(fill="x", pady=(10, 0))
        status_frame.pack_propagate(False)

        self.status_label = Label(status_frame,
                                 text="Beds Allocated",
                                 font=("Arial", 9),
                                 fg="white",
                                 bg="#227C9D")
        self.status_label.pack(side="left", padx=10, pady=5)

        # Add a refresh label for blinking effect
        self.refresh_label = Label(status_frame,
                                   text="⟳ Refreshing...",
                                   font=("Arial", 9),
                                   fg="#e0f7ff",
                                   bg="#227C9D")
        self.refresh_label.pack(side="right", padx=10, pady=5)

        self.time_label = Label(status_frame,
                               text="",
                               font=("Arial", 9),
                               fg="#e0f7ff",
                               bg="#227C9D")
        self.time_label.pack(side="right", padx=10, pady=5)
        self.update_time()

    def update_time(self):
        current_time = time.strftime("%H:%M:%S")
        self.time_label.config(text=f"Last update: {current_time}")
        self.root.after(1000, self.update_time)

    def on_tree_hover(self, event):
        item = self.tree.identify_row(event.y)
        if item:
            self.tree.tk.call(self.tree, "tag", "remove", "highlight")
            self.tree.tk.call(self.tree, "tag", "add", "highlight", [item])
            self.tree.configure(style="Hover.Treeview")

    def on_tree_leave(self, event):
        self.tree.tk.call(self.tree, "tag", "remove", "highlight")
        self.tree.configure(style="Custom.Treeview")

    def on_tree_select(self, event):
        selected = self.tree.selection()
        if selected:
            self.tree.tk.call(self.tree, "tag", "configure", "selected", 
                             background="#e6f3ff", foreground="#227C9D")

    def load_data_from_db(self):
        try:
            self.cursor.execute("SELECT bed_no, patient_name, age, disease, status FROM beds ORDER BY bed_no")
            records = self.cursor.fetchall()
            self.tree.delete(*self.tree.get_children())
            
            for row in records:
                status = row[4]
                tags = ()
                if "critical" in str(status).lower():
                    tags = ("critical",)
                elif "occupied" in str(status).lower():
                    tags = ("occupied",)
                else:
                    tags = ("available",)
                
                self.tree.insert("", "end", values=row, tags=tags)
            
            self.tree.tag_configure("critical", background="#ffebee", foreground="#d32f2f")
            self.tree.tag_configure("occupied", background="#fff3e0", foreground="#f57c00")
            self.tree.tag_configure("available", background="#e8f5e8", foreground="#388e3c")
            
            self.status_label.config(text=f"Beds")
            
        except Exception as e:
            self.status_label.config(text=f"Error: {str(e)}")

    def auto_refresh(self):
        self.load_data_from_db()
        
        # Blinking effect for refresh indicator
        current_color = self.refresh_label.cget("fg")
        new_color = "#ffffff" if current_color == "#e0f7ff" else "#e0f7ff"
        self.refresh_label.config(fg=new_color)
        
        self.root.after(5000, self.auto_refresh)

if __name__ == "__main__":
    DoctorBedView()
