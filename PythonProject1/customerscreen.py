import sys
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QLabel, QFrame, QPushButton,
    QTableWidget, QTableWidgetItem, QMessageBox
)
from PyQt6.QtGui import QPixmap
from PyQt6.QtCore import Qt
from database import get_customer_id_by_email, connect_db


class CustomerScreen(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setGeometry(0, 1, 1800, 950)
        self.setWindowTitle("Customer Dashboard")
        self.current_email = None
        self.internal_info()

    def internal_info(self):
        main_frame = QFrame(self)
        self.setCentralWidget(main_frame)
        main_frame.setStyleSheet("background-color: #F8F8F8;")

        header = QFrame(main_frame)
        header.setGeometry(0, 0, 1800, 120)
        header.setStyleSheet("QFrame { background-color: #99e17a; border: 1.2px solid #4FB12E; }")

        logo = QLabel(header)
        logo.setStyleSheet("border: none;")
        pixmap = QPixmap(r"C:\Users\cgmsyl\Downloads\RdashLogo (1).png")
        logo.setPixmap(pixmap.scaled(280, 275, Qt.AspectRatioMode.KeepAspectRatio,
                                     Qt.TransformationMode.SmoothTransformation))
        logo.setGeometry(15, -60, 280, 275)

        logout_btn = QPushButton("Logout", header)
        logout_btn.setGeometry(1250, 70, 100, 40)
        logout_btn.setStyleSheet("""
            QPushButton {
                background-color: transparent;
                color: blue;
                border-radius: 8px;
                font-weight: bold;
                font-size: 15px;
                border: 1px solid #4FB12E;
            }
            QPushButton:hover { background-color: transparent; }
        """)
        logout_btn.clicked.connect(self.logout)

        menu_btn = QPushButton("Go to Menu", main_frame)
        menu_btn.setGeometry(100, 200, 200, 50)
        menu_btn.setStyleSheet(self._button_style())
        menu_btn.clicked.connect(self.go_to_menu)

        cart_btn = QPushButton("View Cart", main_frame)
        cart_btn.setGeometry(350, 200, 200, 50)
        cart_btn.setStyleSheet(self._button_style())
        cart_btn.clicked.connect(self.go_to_cart)

        history_btn = QPushButton("Order History", main_frame)
        history_btn.setGeometry(590, 200, 200, 50)
        history_btn.setStyleSheet(self._button_style())
        history_btn.clicked.connect(self.show_order_history)

        self.table_frame = QFrame(main_frame)
        self.table_frame.setGeometry(790, 150, 900, 600)
        self.table_frame.setStyleSheet(
            "QFrame { background-color: white; border-radius: 15px; border:1px solid #4FB12E; }"
        )

        self.history_table = QTableWidget(self.table_frame)
        self.history_table.setGeometry(20, 20, 860, 550)
        self.history_table.setColumnCount(4)
        self.history_table.setHorizontalHeaderLabels(["Order ID", "Date", "Total", "Status"])
        self.history_table.setColumnWidth(0, 135)
        self.history_table.setColumnWidth(1, 135)
        self.history_table.setColumnWidth(2, 135)
        self.history_table.setColumnWidth(3, 135)
        self.history_table.setStyleSheet("""
            QHeaderView::section {
                background-color: #4FB12E;
                color: white;
                font-weight: bold;
                font-size: 14px;
                border-radius: 8px;
                border: 2px solid #4FB12E;
            }
            QTableWidget {
                font-size: 13px;
                color: #333;
            }
        """)

    def _button_style(self):
        return """
            QPushButton {
                background-color: #4FB12E;
                color: white;
                font-weight: bold;
                font-size: 16px;
                border-radius: 10px;
            }
            QPushButton:hover {
                background-color: #3A9E24;
            }
        """

    def logout(self):
        from login_screen import loginMain
        reply = QMessageBox.question(
            self, "Logout", "Are you sure you want to log out?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        if reply == QMessageBox.StandardButton.Yes:
            self.close()
            self.login_window = loginMain()
            self.login_window.show()

    def show_order_history(self):
        if not self.current_email:
            QMessageBox.warning(self, "Error", "Email not found. Please log in again.")
            return

        customer_id = get_customer_id_by_email(self.current_email)
        if not customer_id:
            QMessageBox.warning(self, "Error", "Customer not found in database.")
            return

        try:
            conn = connect_db()
            cur = conn.cursor(dictionary=True)
            cur.execute("SELECT OrderID, OrderDate, TotalAmount, Status FROM `order` WHERE CustomerID=%s", (customer_id,))
            orders = cur.fetchall()
            conn.close()
        except Exception as e:
            print("ERROR loading orders:", e)
            QMessageBox.critical(self, "Error", "Failed to fetch order history.")
            return

        self.history_table.setRowCount(0)
        for row_idx, order in enumerate(orders):
            self.history_table.insertRow(row_idx)
            self.history_table.setItem(row_idx, 0, QTableWidgetItem(str(order.get('OrderID'))))
            self.history_table.setItem(row_idx, 1, QTableWidgetItem(str(order.get('OrderDate'))))
            self.history_table.setItem(row_idx, 2, QTableWidgetItem(str(order.get('TotalAmount'))))
            self.history_table.setItem(row_idx, 3, QTableWidgetItem(str(order.get('Status'))))

        QMessageBox.information(self, "Order History", "Order history updated successfully.")

    def go_to_menu(self):
        try:
            from menu import MenuWindow
            self.menu_window = MenuWindow()
            # pass current_email before showing
            self.menu_window.current_email = self.current_email
            self.menu_window.show()
            self.close()
        except Exception as e:
            print("Error opening MenuWindow:", e)
            QMessageBox.critical(self, "Error", f"Failed to open menu: {e}")

    def go_to_cart(self):
        from cart import view_cart
        self.cart_window = view_cart()
        self.cart_window.current_email = self.current_email
        self.cart_window.show()
        self.close()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = CustomerScreen()
    window.show()
    sys.exit(app.exec())