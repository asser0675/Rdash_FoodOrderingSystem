import sys
from functools import partial
from cart_manager import get_cart_items, clear_cart, remove_from_cart, update_quantity
from database import (
    insert_payment, insert_receipt,
    get_customer_id_by_email, process_order
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QPixmap
from PyQt6.QtWidgets import (
    QMainWindow, QFrame, QLabel, QPushButton,
    QApplication, QMessageBox
)


class view_cart(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("View Cart")
        self.setGeometry(0, 1, 1800, 950)
        self.current_email = None
        self.internal_info()

    def internal_info(self):
        # ===== Main Frame =====
        self.main_frame = QFrame(self)
        self.setCentralWidget(self.main_frame)
        self.main_frame.setStyleSheet("background-color: #F8F8F8; border: none;")

        # ===== Header =====
        header = QFrame(self.main_frame)
        header.setGeometry(0, 0, 1800, 120)
        header.setStyleSheet("""
            QFrame {
                background-color: #99e17a;
                border-bottom: 3px solid #4FB12E;
            }
        """)

        # ===== Logo =====
        RDash = QLabel(header)
        pixmap = QPixmap(r"C:\Users\cgmsyl\Downloads\RdashLogo (1).png")
        RDash.setPixmap(pixmap.scaled(280, 275, Qt.AspectRatioMode.KeepAspectRatio,
                                      Qt.TransformationMode.SmoothTransformation))
        RDash.setGeometry(15, -60, 280, 275)
        RDash.setStyleSheet("border: none;")

        # ===== Cart Body =====
        self.center = QFrame(self.main_frame)
        self.center.setGeometry(0, 135, 1800, 950)
        self.center.setStyleSheet("QFrame { background-color: #F8F8F8; border: none; }")

        self.refresh_cart_display()

    def refresh_cart_display(self):
        """Clears and rebuilds the cart display."""
        # Clear previous elements
        for child in self.center.findChildren((QLabel, QPushButton)):
            child.deleteLater()

        cart_items = get_cart_items()
        y_offset = 20
        self.total_amount = 0

        for item in cart_items:
            item_id = item.get("id")
            name = item.get("name", "Unnamed")
            price = float(item.get("price", 0.0))
            quantity = item.get("quantity", 1)
            item_total = price * quantity
            self.total_amount += item_total

            # Item Label (no border)
            label = QLabel(f"{name} - ₱{price:.2f} x {quantity} = ₱{item_total:.2f}", self.center)
            label.setGeometry(50, y_offset, 500, 30)
            label.setStyleSheet("font-size: 15px; color: #333; border: none;")

            # Remove Button (smaller and styled)
            remove_btn = QPushButton("✖", self.center)
            remove_btn.setGeometry(580, y_offset, 28, 28)
            remove_btn.setStyleSheet("""
                QPushButton {
                    background-color: #FF4C4C;
                    color: white;
                    border-radius: 6px;
                    font-weight: bold;
                }
                QPushButton:hover { background-color: #E63C3C; }
            """)
            remove_btn.clicked.connect(partial(self.remove_item, item_id))

            # Quantity Buttons
            inc_btn = QPushButton("+", self.center)
            inc_btn.setGeometry(620, y_offset, 28, 28)
            inc_btn.setStyleSheet("""
                QPushButton {
                    background-color: #4FB12E;
                    color: white;
                    border-radius: 6px;
                    font-weight: bold;
                }
                QPushButton:hover { background-color: #3A9E24; }
            """)
            inc_btn.clicked.connect(partial(self.change_quantity, item_id, 1))

            dec_btn = QPushButton("-", self.center)
            dec_btn.setGeometry(660, y_offset, 28, 28)
            dec_btn.setStyleSheet("""
                QPushButton {
                    background-color: #4FB12E;
                    color: white;
                    border-radius: 6px;
                    font-weight: bold;
                }
                QPushButton:hover { background-color: #3A9E24; }
            """)
            dec_btn.clicked.connect(partial(self.change_quantity, item_id, -1))

            y_offset += 45

        # ===== Total Label =====
        total_label = QLabel(f"Total: ₱{self.total_amount:.2f}", self.center)
        total_label.setGeometry(50, y_offset + 10, 400, 30)
        total_label.setStyleSheet("font-size: 16px; font-weight: bold; color: #087C0E; border: none;")

        # ===== Place Order Button =====
        order_btn = QPushButton("Place Order", self.center)
        order_btn.setGeometry(500, y_offset + 5, 150, 35)
        order_btn.setStyleSheet("""
            QPushButton {
                background-color: #3A9E24;
                color: white;
                border-radius: 8px;
                font-weight: bold;
            }
            QPushButton:hover { background-color: #2e7c1b; }
        """)
        order_btn.clicked.connect(self.place_order)

        # ===== Back Button =====
        back_btn = QPushButton("Back", self.center)
        back_btn.setGeometry(680, y_offset + 5, 120, 35)
        back_btn.setStyleSheet("""
            QPushButton {
                background-color: #087C0E;
                color: white;
                border-radius: 8px;
                font-weight: bold;
            }
            QPushButton:hover { background-color: #066b0a; }
        """)
        back_btn.clicked.connect(self.back_to_customer)

    def remove_item(self, item_id):
        remove_from_cart(item_id)
        self.refresh_cart_display()

    def change_quantity(self, item_id, delta):
        cart_items = get_cart_items()
        for item in cart_items:
            if item["id"] == item_id:
                new_qty = max(1, item["quantity"] + delta)
                update_quantity(item_id, new_qty)
                break
        self.refresh_cart_display()

    def place_order(self):
        cart_items = get_cart_items()
        if not cart_items:
            QMessageBox.warning(self, "Empty Cart", "Your cart is empty.")
            return

        if not self.current_email:
            QMessageBox.warning(self, "Error", "User email not found.")
            return

        customer_id = get_customer_id_by_email(self.current_email)
        if not customer_id:
            QMessageBox.warning(self, "Error", "Customer not found in database.")
            return

        order_id = process_order(customer_id, cart_items, self.total_amount)
        if not order_id:
            QMessageBox.warning(self, "Error", "Failed to process order. Please try again.")
            return

        payment_id = insert_payment(order_id, customer_id, self.total_amount, method="Cash", status="Paid")
        receipt_id = insert_receipt(order_id, customer_id, payment_id)

        clear_cart()
        self.refresh_cart_display()

        from Receipt import ReceiptWindow
        self.receipt_window = ReceiptWindow(order_id, payment_id, receipt_id, self.current_email)
        self.receipt_window.show()
        self.close()

    def back_to_customer(self):
        """Return to CustomerScreen instead of crashing."""
        try:
            from customerscreen import CustomerScreen
            self.customer_window = CustomerScreen()
            self.customer_window.current_email = self.current_email
            self.customer_window.show()
            self.close()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to return to customer screen:\n{e}")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = view_cart()
    window.show()
    sys.exit(app.exec())