import sys
import mysql.connector
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QLabel, QComboBox, QGridLayout, QFrame,
    QPushButton, QHBoxLayout, QGraphicsDropShadowEffect
)
from PyQt5.QtGui import QFont, QColor
from PyQt5.QtCore import Qt
import matplotlib.pyplot as plt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas


class HospitalDashboard(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Divekar Hospital - Dashboard")
        self.setGeometry(150, 50, 1300, 800)
        self.setStyleSheet("""
            QWidget {
                background-color: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                stop:0 #FDFEFE, stop:1 #F3F4F6);
            }
        """)

        # Connect to MySQL Database
        try:
            self.db = mysql.connector.connect(
                host="localhost",
                user="root",
                password="Dhanu@6790",  # replace with your password
                database="hospital"
            )
            self.cursor = self.db.cursor()
        except Exception as e:
            print("Database connection failed:", e)
            sys.exit()

        # Main Layout
        main_layout = QVBoxLayout()

        # Title
        title = QLabel("Divekar Hospital - Real-Time Analytics Dashboard")
        title.setFont(QFont("Segoe UI", 22, QFont.Bold))
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("color: #1E3A8A; margin: 15px 0;")
        main_layout.addWidget(title)

        # Filter dropdown
        '''
        filter_layout = QHBoxLayout()
        self.filter_combo = QComboBox()
        self.filter_combo.addItems(["This Week", "This Month", "This Year"])
        self.filter_combo.setStyleSheet("""
            QComboBox {
                padding: 8px;
                font-size: 14px;
                background-color: #FFFFFF;
                border: 1px solid #DDD;
                border-radius: 6px;
            }
        """)
        
        filter_label = QLabel("Select Period:")
        filter_label.setFont(QFont("Segoe UI", 10))
        filter_layout.addStretch()
        filter_layout.addWidget(filter_label)
        filter_layout.addWidget(self.filter_combo)
        main_layout.addLayout(filter_layout)
        '''

        # ================== Summary Cards ==================
        self.summary_layout = QHBoxLayout()
        main_layout.addLayout(self.summary_layout)

        self.card_doctors = self.create_card("Doctors", "1")
        self.card_staff = self.create_card("Total Staff", "0")
        self.card_nurses = self.create_card("Nurses", "0")
        self.card_revenue = self.create_card("Total Revenue (₹)", "0")

        self.summary_layout.addWidget(self.card_doctors)
        self.summary_layout.addWidget(self.card_staff)
        self.summary_layout.addWidget(self.card_nurses)
        self.summary_layout.addWidget(self.card_revenue)

        # ================== Charts ==================
        # Doctor Performance Chart
        self.chart_doctor = self.create_doctor_chart()
        main_layout.addWidget(self.chart_doctor)

        # Revenue + Bill side-by-side
        self.charts_layout = QHBoxLayout()
        main_layout.addLayout(self.charts_layout)

        self.chart_revenue = self.create_revenue_chart()
        self.charts_layout.addWidget(self.chart_revenue, 70)

        self.chart_bill = self.create_bill_chart()
        self.charts_layout.addWidget(self.chart_bill, 30)

        # Refresh Button
        self.btn_refresh = QPushButton("🔄 Refresh Data")
        self.btn_refresh.setStyleSheet("""
            QPushButton {
                background-color: #FF8C00;
                color: white;
                padding: 10px 16px;
                border-radius: 8px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #F97316;
            }
        """)
        self.btn_refresh.clicked.connect(self.update_dashboard)
        main_layout.addWidget(self.btn_refresh, alignment=Qt.AlignCenter)

        self.setLayout(main_layout)
        self.update_dashboard()

    # ================== Helper Methods ==================
    def create_card(self, title, value):
        card = QFrame()
        card.setStyleSheet("""
            QFrame {
                background-color: #FFFFFF;
                border-radius: 12px;
                border: 1px solid #E5E7EB;
            }
            QFrame:hover {
                border: 1px solid #FF8C00;
            }
        """)
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(20)
        shadow.setXOffset(0)
        shadow.setYOffset(4)
        shadow.setColor(QColor(255, 140, 0, 80))
        card.setGraphicsEffect(shadow)

        vbox = QVBoxLayout()
        label_title = QLabel(title)
        label_title.setFont(QFont("Segoe UI", 11))
        label_value = QLabel(value)
        label_value.setFont(QFont("Segoe UI", 22, QFont.Bold))
        label_value.setStyleSheet("color: #FF8C00;")
        vbox.addWidget(label_title, alignment=Qt.AlignCenter)
        vbox.addWidget(label_value, alignment=Qt.AlignCenter)
        card.setLayout(vbox)
        return card

    # Doctor bar chart
    def create_doctor_chart(self):
        try:
            self.cursor.execute("SELECT full_name FROM staff WHERE department='Doctor';")
            doctors = [r[0] for r in self.cursor.fetchall()]
            patients_treated = [30 + i*5 for i in range(len(doctors))]  # demo
        except:
            doctors = ["Doctor1", "Doctor2"]
            patients_treated = [50, 40]

        fig, ax = plt.subplots(figsize=(6,3))
        ax.bar(doctors, patients_treated, color=["#81c784", "#e57373"])
        ax.set_title("Doctor-wise Patient Performance", fontsize=13, fontweight='bold')
        ax.set_ylabel("Patients Treated")
        ax.grid(True, axis='y', linestyle='--', alpha=0.6)
        plt.tight_layout()
        return FigureCanvas(fig)

    # Revenue line chart
    def create_revenue_chart(self):
        try:
            self.cursor.execute("SELECT month, total_revenue FROM revenue;")
            data = self.cursor.fetchall()
            months = [row[0] for row in data]
            revenue = [float(row[1]) for row in data]
        except:
            months = ["Jan", "Feb", "Mar"]
            revenue = [100000, 120000, 90000]

        fig, ax = plt.subplots(figsize=(6,3))
        ax.plot(months, revenue, marker='o', linewidth=2.5, color="#227C9D")
        ax.fill_between(months, revenue, color="#227C9D", alpha=0.3)
        ax.set_title("Monthly Revenue", fontsize=13, fontweight='bold')
        ax.set_ylabel("Revenue (₹)")
        ax.grid(True, linestyle='--', alpha=0.6)
        plt.tight_layout()
        return FigureCanvas(fig)

    # Bill pie chart
    def create_bill_chart(self, paid=75, pending=25):
        fig, ax = plt.subplots(figsize=(4,4))
        labels = ['Paid', 'Pending']
        sizes = [paid, pending]
        colors = ['#f28b30', '#FDBA74']
        wedges, texts, autotexts = ax.pie(
            sizes, labels=labels, colors=colors,
            autopct='%1.1f%%', startangle=90, textprops={'color':"white"}
        )
        for t in texts:
            t.set_fontsize(10)
        ax.set_title("Bill Status", fontsize=13, fontweight='bold')
        plt.tight_layout()
        return FigureCanvas(fig)

    # ================== Update Dashboard ==================
    def update_dashboard(self):
        try:
            # Staff & doctors & nurses
            self.cursor.execute("SELECT COUNT(*) FROM staff;")
            total_staff = self.cursor.fetchone()[0]

            self.cursor.execute("SELECT COUNT(*) FROM staff WHERE department='Doctor';")
            total_doctors = self.cursor.fetchone()[0]

            self.cursor.execute("SELECT COUNT(*) FROM staff WHERE department='Nursing';")
            total_nurses = self.cursor.fetchone()[0]

            # Total revenue
            try:
                self.cursor.execute("SELECT SUM(total_revenue) FROM revenue;")
                total_revenue = self.cursor.fetchone()[0] or 0
            except:
                total_revenue = 0

            # Update cards
            self.card_staff.layout().itemAt(1).widget().setText(str(total_staff))
            self.card_doctors.layout().itemAt(1).widget().setText(str(total_doctors))
            self.card_nurses.layout().itemAt(1).widget().setText(str(total_nurses))
            self.card_revenue.layout().itemAt(1).widget().setText(f"{total_revenue:,.0f}")

            # Refresh doctor chart
            self.chart_doctor.setParent(None)
            self.chart_doctor = self.create_doctor_chart()
            self.layout().insertWidget(1, self.chart_doctor)

            # Refresh revenue chart
            self.chart_revenue.setParent(None)
            self.chart_revenue = self.create_revenue_chart()
            self.charts_layout.insertWidget(0, self.chart_revenue)

            # Refresh bill chart
            self.chart_bill.setParent(None)
            self.chart_bill = self.create_bill_chart()
            self.charts_layout.insertWidget(1, self.chart_bill)

        except Exception as e:
            print("Error updating dashboard:", e)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = HospitalDashboard()
    window.show()
    sys.exit(app.exec_())