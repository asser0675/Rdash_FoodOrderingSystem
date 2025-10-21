from database import login_customer
from PyQt6 import QtWidgets
from PyQt6.QtWidgets import (QGraphicsBlurEffect, QLineEdit, QCheckBox
                             )

import sys
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QPushButton, QLabel,
    QWidget, QFrame, QGraphicsDropShadowEffect, QMessageBox
)
from PyQt6.QtGui import QPixmap
from PyQt6.QtCore import Qt

class RDash_Welcome(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("R-Dash Welcome screen")
        self.setGeometry(0, 1, 1800, 950)
        self.internal_info()

    def show_login_screen(self):
        try:
            from login_screen import loginMain
            self.login_screen = loginMain()
            self.login_screen.show()
            self.hide()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to open login screen:\n{e}")

    def open_signup(self):
        try:
            from signup_screen import signup_screen  # local import to avoid circular import
            self.signup_screen = signup_screen()
            self.signup_screen.show()
            self.close()
        except Exception as e:

            QMessageBox.critical(self, "Error", f"Failed to open login screen:\n{e}")

    def show_open_menu(self):
        try:
            from menu import MenuWindow
            self.menu_screen = MenuWindow()
            self.menu_screen.show()
            self.close()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"failed to open login screen:\n{e}")


    def internal_info(self):
        main_frame = QFrame(self)
        self.setCentralWidget(main_frame)

        header = QFrame(main_frame)
        header.setGeometry(0, 0, 1800, 120)
        header.setStyleSheet("QFrame { background-color: #99e17a; } border: 10px solid #4FB12E")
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

        center = QFrame(main_frame)
        center.setGeometry(0, 135, 1800, 950)
        center.setStyleSheet("QFrame { background-color: #F8F8F8; }")

        footer_picture = QLabel(center)
        footer_picture.setGeometry(130, 20, 1100, 163)
        footer_picture.setStyleSheet("border: 2px solid #4FB12E; border-radius: 6px;")
        scaled_pixmap2 = QPixmap(r"C:\Users\cgmsyl\Downloads\midframe.jpg")
        footer_picture.setPixmap(scaled_pixmap2.scaled(
            1100, 163, Qt.AspectRatioMode.IgnoreAspectRatio,
            Qt.TransformationMode.SmoothTransformation))

        bottom_panel = QFrame(center)
        bottom_panel.setGeometry(170, 220, 470, 350)
        bottom_panel.setStyleSheet("QFrame { background-color:#F8F8F8; border: 3px solid #4FB12E; }")
        shadow2 = QGraphicsDropShadowEffect()
        shadow2.setBlurRadius(16)
        shadow2.setOffset(0, 7)
        bottom_panel.setGraphicsEffect(shadow2)

        static_pic = QLabel(bottom_panel)
        static_pic.setGeometry(0, 0, 470, 350)
        scaled_pixmap3 = QPixmap(r"C:\Users\cgmsyl\Downloads\static.jpg")
        static_pic.setPixmap(scaled_pixmap3.scaled(
            470, 350, Qt.AspectRatioMode.IgnoreAspectRatio,
            Qt.TransformationMode.SmoothTransformation))

        desc = QLabel("A TASTE YOU WILL\nSURELY MISS", main_frame)
        desc.setGeometry(700, 370, 500, 150)
        desc.setStyleSheet("color: #242424; font-size: 40px; font-family: Arial; font-weight: bold;")

        desc2 = QLabel("Browse our menu for more pizzalicious\nflavor ", main_frame)
        desc2.setGeometry(700, 380, 400, 300)
        desc2.setStyleSheet("color: #242424; font-size: 23px; font-family: Arial; font-weight: semibold;")

        exit_btn = QPushButton("Not now", main_frame)
        exit_btn.setGeometry(700, 565, 120, 40)
        exit_btn.setStyleSheet("""
            QPushButton {
                background-color: transparent;
                color: blue;
                border: none;
                border-radius: 8px;
                font-size: 16px;
            }
        """)
        exit_btn.clicked.connect(QApplication.quit)

        menu_btn = QPushButton("Menu", main_frame)
        menu_btn.setGeometry(910, 563, 110, 40)
        menu_btn.setStyleSheet("""
            QPushButton {
                background-color: #4FB12E;
                color: #F8F8F8;
                border: none;
                border-radius: 8px;
                font-size: 16px;
            }
            QPushButton:hover { background-color: #3A9E24; }
        """)
        menu_btn.clicked.connect(self.show_open_menu)
        signup_btn = QPushButton("Sign up", header)
        signup_btn.setGeometry(1114, 60, 100, 40)
        signup_btn.setStyleSheet("""
            QPushButton {
                background-color: #4FB12E;
                color: #F8F8F8;
                border: none;
                border-radius: 8px;
                font-size: 16px;
            }
            QPushButton:hover { background-color: #3A9E24; }
        """)
        signup_btn.clicked.connect(self.open_signup)
        login_btn = QPushButton("Login", header)
        login_btn.setGeometry(1225, 60, 100, 40)
        login_btn.setStyleSheet("""
            QPushButton {
                background-color: transparent;
                color: #F8F8F8;
                border: 2px solid #4FB12E;
                border-radius: 8px;
                font-size: 16px;
            }
            QPushButton:hover { background-color: #3A9E24; }
        """)
        login_btn.clicked.connect(self.show_login_screen)

class loginMain(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setGeometry(0, 1, 1800, 950)
        self.internal_info()

    def handle_login(self):
        email = self.email_input.text()
        password = self.password_input.text()
        if not email or not password:
            QtWidgets.QMessageBox.warning(self, "Error", "Please enter both email and password.")
            return
        if login_customer(email, password):
            from customerscreen import CustomerScreen
            self.customer_window = CustomerScreen()
            self.customer_window.current_email = email
            self.customer_window.show()
            self.close()

        else:
            QtWidgets.QMessageBox.warning(self, "Error", "Invalid Email or password")

    def open_admin(self):
        from adminlogin import Admin_Login
        self.adminlogin = Admin_Login()
        self.adminlogin.show()
        self.close()

    def back_to_welcome(self):
        # from login_screen import RDash_Welcome
        self.welcome_screen = RDash_Welcome()
        self.welcome_screen.show()
        self.close()

    def internal_info(self):
        main = QWidget(self)
        self.setCentralWidget(main)

        center = QFrame(main)
        center.setGeometry(-1, 0, 1800, 950)
        center.setStyleSheet("QFrame { background-color: #A8D5BA; }")
        blur_effect = QGraphicsBlurEffect()
        blur_effect.setBlurRadius(30)
        center.setGraphicsEffect(blur_effect)

        Paneleft = QFrame(main)
        Paneleft.setGeometry(300, 170, 750, 430)
        Paneleft.setStyleSheet("""
        QFrame {
            background-color: #F8F8F8;
            border: 2px solid #4FB12E;
            border-radius: 5px;
        }""")
        RDash = QLabel(Paneleft)
        RDash.setStyleSheet("border: none;")
        pixmap = QPixmap(r"C:\Users\cgmsyl\Downloads\RdashLogo (1).png")
        RDash.setPixmap(pixmap.scaled(280, 275, Qt.AspectRatioMode.KeepAspectRatio,
                                      Qt.TransformationMode.SmoothTransformation))
        RDash.setGeometry(35,-1, 280, 275)

        # Email field
        self.email_input = QLineEdit(Paneleft)
        self.email_input.setPlaceholderText("Email")
        self.email_input.setGeometry(46, 180, 250, 40)
        self.email_input.setStyleSheet("""
            QLineEdit {
                background-color: white;
                border: 2px solid #4FB12E;
                border-radius: 6px;
                padding: 5px;
                font-size: 16px;
                font-weight: bold;
                color: #242424;
            }
        """)
        # Password field
        self.password_input = QLineEdit(Paneleft)
        self.password_input.setPlaceholderText("Password")
        self.password_input.setEchoMode(QLineEdit.EchoMode.Password)
        self.password_input.setGeometry(46, 230, 250, 40)
        self.password_input.setStyleSheet("""
            QLineEdit {
                background-color: white;
                border: 2px solid #4FB12E;
                border-radius: 6px;
                padding: 5px;
                font-size: 16px;
                font-weight: bold;
                color: #242424;
            }
        """)
        self.show_pass = QCheckBox("Show Password", self)
        self.show_pass.setGeometry(347, 438, 150, 25)
        self.show_pass.stateChanged.connect(self.toggle_password)

        # Login button
        login_btn = QPushButton("Login", Paneleft)
        login_btn.setGeometry(152, 325, 140, 40)
        login_btn.setStyleSheet("""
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
        login_btn.clicked.connect(self.handle_login)

        cancel_btn = QPushButton("Cancel", self)
        cancel_btn.setGeometry(350,499, 40, 30)
        cancel_btn.setStyleSheet("""
            QPushButton {
                background-color: transparent;
                color: blue;
                border: none;
                border-radius: 8px;
                font-size: 14px;
            }
            QPushButton:hover {
                text-decoration: underline;
            }
        """)
        cancel_btn.clicked.connect(self.back_to_welcome)

        admin_btn = QPushButton("Admin", self)
        admin_btn.setGeometry(535, 438, 80, 25)
        admin_btn.setStyleSheet("""
            QPushButton {
                background-color: transparent;
                color: blue;
                border: none;
                font-size: 13px;
            }
            QPushButton:hover {
                text-decoration: underline;
            }
        """)
        admin_btn.clicked.connect(self.open_admin)

        # Right image
        top_picture = QLabel(Paneleft)
        top_picture.setGeometry(340, 0, 420, 430)
        top_picture.setStyleSheet("border: none;")
        scaled_pixmap = QPixmap(r"C:\Users\cgmsyl\Downloads\top.jpg")
        top_picture.setPixmap(
            scaled_pixmap.scaled(410, 430, Qt.AspectRatioMode.IgnoreAspectRatio,
                                 Qt.TransformationMode.SmoothTransformation))

    def toggle_password(self, state):
        if state == Qt.CheckState.Checked:
            self.password_input.setEchoMode(QLineEdit.EchoMode.Normal)
        else:
            self.password_input.setEchoMode(QLineEdit.EchoMode.Password)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = RDash_Welcome()
    window.show()
    sys.exit(app.exec())