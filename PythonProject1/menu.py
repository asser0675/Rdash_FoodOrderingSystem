from database import load_from_db, get_categories
from cart_manager import add_to_cart
import sys
from PyQt6.QtWidgets import QApplication, QMainWindow, QWidget, QLabel, QPushButton, QFrame, QScrollArea
from PyQt6.QtGui import QPixmap, QFont
from PyQt6.QtCore import Qt


class MenuWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setGeometry(0, 1, 1800, 950)
        self.setWindowTitle("RDash Menu")
        self.items = []
        self.container = None
        self.internal_info()
        print("MenuWindow initialized")

    def back_to_welcome(self):
        try:
            from login_screen import RDash_Welcome
            self.welcome_screen = RDash_Welcome()
            self.welcome_screen.show()
            self.close()
        except Exception as e:
            print("Error returning to welcome screen:", e)

    def fetch_menu_items(self, category=None):
        try:
            self.items = load_from_db(category)
            if not self.items:
                print("No menu items found.")
        except Exception as e:
            print("Error loading menu items:", e)
            self.items = []

    def back_to_customer(self):
        try:
            from customerscreen import CustomerScreen
            self.customer_window = CustomerScreen()
            # Pass the logged-in email
            self.customer_window.current_email = getattr(self, "current_email", None)

            if self.customer_window.current_email:
                self.customer_window.show_order_history()

            self.customer_window.show()
            self.close()
        except Exception as e:
            print("Error returning to customer screen:", e)

    def filter_by_category(self, category):
        self.fetch_menu_items(category)
        self.render_menu_items()
        print("Rendering menu items:", len(self.items))

    def render_menu_items(self):
        if not self.container:
            print("Container not initialized yet.")
            return

        for child in self.container.findChildren(QFrame):
            child.deleteLater()

        scroll_width = self.container.width()
        card_width = 390
        card_height = 120
        spacing_x = 29
        spacing_y = 28
        num_cols = max(1, scroll_width // (card_width + spacing_x))
        row = 0
        col = 0
        total_row_width = num_cols * card_width + (num_cols - 1) * spacing_x
        x_offset = max(0, (scroll_width - total_row_width) // 2)

        for index, item in enumerate(self.items):
            x = x_offset + col * (card_width + spacing_x)
            y = spacing_y + row * (card_height + spacing_y)

            card = QFrame(self.container)
            card.setGeometry(x, y, card_width, card_height)
            card.setStyleSheet("""
                QFrame {
                    background-color: white;
                    border: 1px solid #A266FF;
                    border-radius: 12px;
                }
            """)

            image_label = QLabel(card)
            pixmap = QPixmap(item["img"])
            if pixmap.isNull():
                pixmap = QPixmap(r"C:\Users\cgmsyl\Downloads\placeholder.png")
            image_label.setPixmap(pixmap.scaled(100, 100, Qt.AspectRatioMode.KeepAspectRatioByExpanding))
            image_label.setGeometry(10, 10, 100, 100)
            image_label.setStyleSheet("border-radius: 6px;")

            name = QLabel(item["name"], card)
            name.setGeometry(120, 10, 230, 25)
            name.setFont(QFont("Arial", 14, QFont.Weight.Bold))
            name.setStyleSheet("color: #242424; border: none;")

            desc = QLabel(item["desc"], card)
            desc.setGeometry(120, 35, 220, 40)
            desc.setWordWrap(True)
            desc.setStyleSheet("color: #555555; font-size: 12px; border: none;")

            price = QLabel(f"₱{item['price']}", card)
            price.setGeometry(120, 80, 120, 20)
            price.setFont(QFont("Arial", 13))
            price.setStyleSheet("color: #087C0E; font-weight: bold; border: none;")

            toggle = QPushButton("Select", card)
            toggle.setGeometry(270, 80, 70, 28)
            toggle.setCheckable(True)
            toggle.setStyleSheet("""
                QPushButton {
                    background-color: #E8FFF1;
                    border: 1px solid #A266FF;
                    border-radius: 8px;
                    padding: 3px 6px;
                }
                QPushButton:checked {
                    background-color: #A266FF;
                    color: white;
                }
            """)
            toggle.clicked.connect(lambda checked, i=item: add_to_cart(i))

            col += 1
            if col >= num_cols:
                col = 0
                row += 1

        self.container.setMinimumHeight((row + 1) * (card_height + spacing_y) + spacing_y)

    def internal_info(self):
        main = QWidget(self)
        self.setCentralWidget(main)
        main.setStyleSheet("background-color: #FAF9F9;")

        header = QFrame(main)
        header.setGeometry(0, 0, 1800, 200)
        header.setStyleSheet("background-color: #99e17a; border-bottom: 2px solid #4FB12E;")

        RDash = QLabel(header)
        pixmap = QPixmap(r"C:\Users\cgmsyl\Downloads\RdashLogo (1).png")
        RDash.setPixmap(pixmap.scaled(300, 190, Qt.AspectRatioMode.KeepAspectRatio,
                                      Qt.TransformationMode.SmoothTransformation))
        RDash.setGeometry(10, -30, 300, 190)
        RDash.setStyleSheet("border: none;")

        # categories = get_categories()
        # x_offset = 130
        # for category in categories:
        #     btn = QPushButton(category, header)
        #     btn.setGeometry(x_offset, 155, 120, 35)
        #     btn.clicked.connect(lambda checked, c=category: self.filter_by_category(c))
        #     btn.setStyleSheet("""
        #         QPushButton {
        #             background-color: #4FB12E;
        #             color: white;
        #             border: 2px solid #4FB12E;
        #             border-radius: 8px;
        #             font-weight: bold;
        #         }
        #         QPushButton:hover {
        #             background-color: #3A9E24;
        #         }
        #     """)
        #     x_offset += 140
        #
        # show_all_btn = QPushButton("Show All", header)
        # show_all_btn.setGeometry(x_offset, 155, 120, 35)
        # show_all_btn.clicked.connect(lambda: self.filter_by_category(None))
        # show_all_btn.setStyleSheet("""
        #     QPushButton {
        #         background-color: #4FB12E;
        #         color: white;
        #         border: 2px solid #4FB12E;
        #         border-radius: 8px;
        #         font-weight: bold;
        #     }
        #     QPushButton:hover {
        #         background-color: #3A9E24;
        #     }
        # """)

        back_btn = QPushButton("Back", header)
        back_btn.setGeometry(960, 155, 120, 35)
        back_btn.setStyleSheet("""
            QPushButton {
                background-color: transparent;
                color: Blue;
                border: none;
                border-radius: 8px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #3A9E24;
                color: white;
            }
        """)
        back_btn.clicked.connect(self.back_to_customer)
        back_btn.raise_()  # ensure it's clickable

        btn3 = QPushButton("View Cart", header)
        btn3.setGeometry(1100, 155, 120, 35)
        btn3.setStyleSheet("""
            QPushButton {
                background-color: #4FB12E;
                color: white;
                border: 2px solid #4FB12E;
                border-radius: 8px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #3A9E24;
            }
        """)
        btn3.clicked.connect(self.open_cart)

        btn2 = QPushButton("Home", header)
        btn2.setGeometry(1235, 155, 120, 35)
        btn2.setStyleSheet("""
            QPushButton {
                background-color: #4FB12E;
                color: white;
                border: 2px solid #4FB12E;
                border-radius: 8px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #3A9E24;
            }
        """)
        btn2.clicked.connect(self.back_to_welcome)

        scroll = QScrollArea(main)
        scroll.setGeometry(50, 210, 1260, 700)
        scroll.setWidgetResizable(True)
        scroll.setStyleSheet("""
            QScrollArea {
                background-color: transparent;
                border: none;
            }
        """)

        container = QWidget()
        scroll.setWidget(container)
        self.container = container

        self.fetch_menu_items()
        self.render_menu_items()

    def open_cart(self):
        try:
            from cart import view_cart
            self.cart_window = view_cart()
            self.cart_window.current_email = getattr(self, "current_email", None)
            self.cart_window.show()
        except Exception as e:
            print("Error opening cart:", e)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MenuWindow()
    window.show()
    sys.exit(app.exec())