import sys
from datetime import datetime
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QLabel, QFrame, QWidget,
    QPushButton, QTableWidget, QTableWidgetItem, QMessageBox, QGraphicsDropShadowEffect,
    QDialog, QVBoxLayout, QHBoxLayout
)
from PyQt6.QtGui import QPixmap, QFont
from PyQt6.QtCore import Qt
from database import (
    view_all_menu_items, change_menu_status, view_all_orders,
    change_order_status, get_order_items, admin_info
)
from login_screen import loginMain


class AdminScreen(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setGeometry(0, 1, 1800, 950)
        self.setWindowTitle("Admin Dashboard")
        self.internal_info()

    def internal_info(self):
        main = QFrame(self)
        self.setCentralWidget(main)
        main.setStyleSheet("background-color: #F8F8F8;")

        # Header
        header = QFrame(main)
        header.setGeometry(0, 0, 1800, 120)
        header.setStyleSheet("QFrame { background-color: #99e17a; border: 1px solid #4FB12E; }")

        RDash = QLabel(header)
        RDash.setStyleSheet("border: none;")
        pixmap = QPixmap(r"C:\Users\cgmsyl\Downloads\RdashLogo (1).png")
        RDash.setPixmap(pixmap.scaled(280, 275, Qt.AspectRatioMode.KeepAspectRatio,
                                      Qt.TransformationMode.SmoothTransformation))
        RDash.setGeometry(15, -60, 280, 275)

        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(15)
        shadow.setOffset(0, 7)
        header.setGraphicsEffect(shadow)

        admin = admin_info()
        if admin:
            title = QLabel(f"Admin ID: {admin['AdminID']}", main)
        else:
            title = QLabel("Admin ID: Unknown", main)
        title.setGeometry(1125, 160, 200, 50)
        title.setStyleSheet("QLabel { border: none; }")
        title.setFont(QFont("Arial", 16, QFont.Weight.Bold))

        # Logout button
        self.logout_btn = QPushButton("Logout", header)
        self.logout_btn.setGeometry(1270, 65, 85, 48)
        self.logout_btn.setStyleSheet("""
            QPushButton {
                background-color: transparent;
                color: white;
                font-weight: bold;
                border-radius: 10px;
                font-size: 16px;
                border: 1px solid #4FB12E;
            }
            QPushButton:hover {
                background-color: #3A9E24;
            }
        """)
        self.logout_btn.clicked.connect(self.logout)
        self.logout_btn.raise_()

        # Menu Buttons
        menu_btn = QPushButton("Manage Menu", main)
        menu_btn.setGeometry(85, 148, 200, 50)
        menu_btn.setStyleSheet(self.button_style())
        menu_btn.clicked.connect(self.show_manage_menu)

        report_btn = QPushButton("Menu Availability Report", main)
        report_btn.setGeometry(300, 148, 250, 50)
        report_btn.setStyleSheet(self.button_style())
        report_btn.clicked.connect(self.show_menu_report)

        orders_btn = QPushButton("View & Manage Orders", main)
        orders_btn.setGeometry(570, 148, 250, 50)
        orders_btn.setStyleSheet(self.button_style())
        orders_btn.clicked.connect(self.show_orders)

        # Table
        self.table_frame = QFrame(main)
        self.table_frame.setGeometry(80, 220, 1220, 520)
        self.table_frame.setStyleSheet(
            "QFrame { background-color: white; border-radius: 15px; border: 1px solid #4FB12E; }"
        )

        self.table = QTableWidget(self.table_frame)
        self.table.setGeometry(20, 20, 1180, 500)
        self.table.setStyleSheet("""
            QHeaderView::section {
                background-color: #4FB12E;
                color: white;
                font-weight: bold;
                font-size: 14px;
            }
            QTableWidget {
                font-size: 13px;
                color: #333;
            }
        """)

    def button_style(self):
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
        reply = QMessageBox.question(
            self, "Logout", "Are you sure you want to logout?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        if reply == QMessageBox.StandardButton.Yes:
            self.close()
            self.login_screen = loginMain()
            self.login_screen.show()

    def show_manage_menu(self):
        data = view_all_menu_items()
        self.table.clear()
        self.table.setColumnCount(6)
        self.table.setHorizontalHeaderLabels(
            ["Menu ID", "Name", "Description", "Price", "Availability", "Action"]
        )
        self.table.setRowCount(len(data))
        self.table.setColumnWidth(5, 200)

        for i, row in enumerate(data):
            for j, val in enumerate(row):
                self.table.setItem(i, j, QTableWidgetItem(str(val)))

            toggle_btn = QPushButton("Toggle", self.table)
            toggle_btn.setFixedSize(100, 30)
            toggle_btn.setStyleSheet(
                "background-color: #FFC107; color: black; font-weight: bold; border-radius: 6px;"
            )
            toggle_btn.clicked.connect(
                lambda checked, mid=row[0], status=row[4]: self.toggle_menu_status(mid, status)
            )
            self.table.setCellWidget(i, 5, toggle_btn)
            self.table.setRowHeight(i, 45)

    def toggle_menu_status(self, menu_id, current_status):
        new_status = "Unavailable" if current_status == "Available" else "Available"
        change_menu_status(menu_id, new_status)
        QMessageBox.information(self, "Status Updated", f"Menu ID {menu_id} is now {new_status}.")
        self.show_manage_menu()

    def show_menu_report(self):
        data = view_all_menu_items()
        available = sum(1 for item in data if item[4] == "Available")
        unavailable = len(data) - available

        self.table.clear()
        self.table.setColumnCount(2)
        self.table.setRowCount(2)
        self.table.setHorizontalHeaderLabels(["Status", "Count"])
        self.table.setColumnWidth(0, 250)
        self.table.setColumnWidth(1, 200)

        self.table.setItem(0, 0, QTableWidgetItem("Available"))
        self.table.setItem(0, 1, QTableWidgetItem(str(available)))
        self.table.setItem(1, 0, QTableWidgetItem("Unavailable"))
        self.table.setItem(1, 1, QTableWidgetItem(str(unavailable)))

    def show_orders(self):
        data = view_all_orders()
        self.table.clear()
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels(
            ["Order ID", "Customer ID", "Status", "Total Amount", "Action"]
        )
        self.table.setRowCount(len(data))
        self.table.setColumnWidth(4, 260)

        for i, row in enumerate(data):
            for j in range(4):
                self.table.setItem(i, j, QTableWidgetItem(str(row[j])))

            view_btn = QPushButton("View Details", self.table)
            view_btn.setFixedSize(110, 30)
            view_btn.setStyleSheet(
                "background-color: #FFC107; color: black; font-weight: bold; border-radius: 6px;"
            )
            view_btn.clicked.connect(lambda checked, oid=row[0]: self.view_order_items(oid))

            complete_btn = QPushButton("Mark Completed", self.table)
            complete_btn.setFixedSize(120, 30)
            complete_btn.setStyleSheet(
                "background-color: #4FB12E; color: white; font-weight: bold; border-radius: 6px;"
            )
            complete_btn.clicked.connect(lambda checked, oid=row[0]: self.mark_order_completed(oid))

            action_layout = QHBoxLayout()
            action_layout.addWidget(view_btn)
            action_layout.addWidget(complete_btn)
            action_layout.setContentsMargins(10, 2, 10, 2)
            action_layout.setSpacing(10)
            action_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

            action_widget = QWidget()
            action_widget.setLayout(action_layout)
            self.table.setCellWidget(i, 4, action_widget)
            self.table.setRowHeight(i, 45)

    def mark_order_completed(self, order_id):
        change_order_status(order_id, "Completed")
        QMessageBox.information(self, "Order Updated", f"Order {order_id} marked as completed.")
        self.show_orders()

    def view_order_items(self, order_id):
        dialog = OrderItemsDialog(order_id)
        dialog.exec()


class OrderItemsDialog(QDialog):
    def __init__(self, order_id):
        super().__init__()
        self.setWindowTitle(f"Order Details — Order #{order_id}")
        self.setGeometry(250, 250, 900, 400)
        self.setStyleSheet("background-color: #F8F8F8;")

        layout = QVBoxLayout()
        self.table = QTableWidget()
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels(["Menu Item ID", "Menu Item", "Quantity", "Subtotal", "CustomerID"])
        layout.addWidget(self.table)
        self.setLayout(layout)

        data = get_order_items(order_id)
        self.table.setRowCount(len(data))
        for i, (menu_id, menu, qty, sub, cid) in enumerate(data):
            self.table.setItem(i, 0, QTableWidgetItem(str(menu_id)))
            self.table.setItem(i, 1, QTableWidgetItem(str(menu)))
            self.table.setItem(i, 2, QTableWidgetItem(str(qty)))
            self.table.setItem(i, 3, QTableWidgetItem(f"₱{sub}"))
            self.table.setItem(i, 4, QTableWidgetItem(str(cid)))


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = AdminScreen()
    window.show()
    sys.exit(app.exec())