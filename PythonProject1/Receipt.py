import sys
from database import connect_db
from PyQt6.QtWidgets import QApplication, QMainWindow, QFrame, QLabel, QPushButton
from PyQt6.QtGui import QFont, QPixmap
from PyQt6.QtCore import Qt


class ReceiptWindow(QMainWindow):
    def __init__(self, order_id, payment_id, receipt_id, email):
        super().__init__()
        self.setWindowTitle("Receipt")
        self.setGeometry(400, 150, 600, 480)
        self.order_id = order_id
        self.payment_id = payment_id
        self.receipt_id = receipt_id
        self.email = email
        self.init_ui()
        self.load_receipt()

    def init_ui(self):
        self.frame = QFrame(self)
        self.setCentralWidget(self.frame)
        self.frame.setStyleSheet("background-color: #F8F8F8;")

        header = QFrame(self.frame)
        header.setGeometry(0, 0, 600, 80)
        header.setStyleSheet("background-color: #4FB12E; border-bottom: 3px solid #087C0E;")

        title = QLabel("R-Dash Receipt", header)
        title.setGeometry(0, 0, 600, 80)
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet("color: white; font-size: 26px; font-weight: bold;")

        # logo = QLabel(header)
        # logo.setStyleSheet("border: none")
        # pixmap = QPixmap(r"C:\Users\cgmsyl\Downloads\RdashLogo (1).png")
        # logo.setPixmap(pixmap.scaled(280, 275, Qt.AspectRatioMode.KeepAspectRatio,
        #                              Qt.TransformationMode.SmoothTransformation))
        # logo.setGeometry(15, -60, 280, 275)

        self.info = QLabel("", self.frame)
        self.info.setGeometry(50, 100, 500, 300)
        self.info.setWordWrap(True)
        self.info.setStyleSheet("font-size: 15px; color: #333;")
        self.info.setTextFormat(Qt.TextFormat.RichText)

        home_btn = QPushButton("Home", self.frame)
        home_btn.setGeometry(240, 420, 120, 40)
        home_btn.setStyleSheet("""
            QPushButton {
                background-color: #087C0E; 
                color: white; 
                border-radius: 8px; 
                font-weight: bold;
            }
            QPushButton:hover { background-color: #066b0a; }
        """)
        home_btn.clicked.connect(self.go_home)

    def load_receipt(self):
        conn = connect_db()
        cur = conn.cursor(dictionary=True)
        cur.execute("""
            SELECT r.ReceiptID, o.OrderID, o.OrderDate, c.FullName, c.Email,
                   p.PaymentID, p.Amount, p.Method, p.Status, r.TimeStamp
            FROM receipt r
            JOIN `order` o ON r.OrderID = o.OrderID
            JOIN customer c ON r.CustomerID = c.CustomerID
            JOIN payment p ON r.PaymentID = p.PaymentID
            WHERE r.ReceiptID = %s
        """, (self.receipt_id,))
        data = cur.fetchone()
        conn.close()

        if not data:
            self.info.setText("Receipt not found.")
            return

        amount = data['Amount'] or 0.0
        self.info.setText(f"""
<b>Receipt ID:</b> {data['ReceiptID']}<br>
<b>Order ID:</b> {data['OrderID']}<br>
<b>Payment ID:</b> {data['PaymentID']}<br>
<b>Customer:</b> {data['FullName']} ({data['Email']})<br>
<b>Amount Paid:</b> ₱{float(amount):.2f}<br>
<b>Method:</b> {data['Method']}<br>
<b>Status:</b> {data['Status']}<br>
<b>Order Date:</b> {data['OrderDate']}<br>
<b>Receipt Issued:</b> {data['TimeStamp']}
""")

    def go_home(self):
        from customerscreen import CustomerScreen
        self.customer_window = CustomerScreen()
        self.customer_window.current_email = self.email
        self.customer_window.show()
        self.close()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    win = ReceiptWindow(1, 1, 1, )
    win.show()
    sys.exit(app.exec())