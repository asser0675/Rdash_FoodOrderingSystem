import sys
from database import login_admin

from PyQt6 import QtWidgets
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QPushButton, QLabel,
    QWidget, QFrame, QGraphicsBlurEffect, QLineEdit
)
from PyQt6.QtGui import QPixmap
from PyQt6.QtCore import Qt


class Admin_Login(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setGeometry(0, 1, 1800, 950)
        self.internal_info()

    def handled_login(self):
        email = self.email_input.text()
        password = self.password_input.text()
        if not email or not password:
            QtWidgets.QMessageBox.warning(self, "Error", "Please enter both email and password.")
            return
        if login_admin(email, password):
            QtWidgets.QMessageBox.information(self, "Success", "Login successful!")
            from adminscreen import AdminScreen
            self.adminscreen = AdminScreen()
            self.adminscreen.show()
            self.close()
        else:
            QtWidgets.QMessageBox.warning(self, "Error", "Invalid Email or password")

    def back_to_welcome(self):
        from login_screen import RDash_Welcome
        self.welcome_screen = RDash_Welcome()
        self.welcome_screen.show()
        self.close()

    # def adminscreen(self):
    #     from adminscreen import AdminScreen
    #     self.adminscreen = AdminScreen()
    #     self.adminscreen.show()
    #     self.close()


    def internal_info(self):
        main = QWidget(self)
        self.setCentralWidget(main)

        center = QFrame(main)
        center.setGeometry(0, 0, 1800, 950)
        center.setStyleSheet("QFrame { background-color: #A8D5BA; }")
        blur_effect = QGraphicsBlurEffect()
        blur_effect.setBlurRadius(30)
        center.setGraphicsEffect(blur_effect)

        Paneleft = QFrame(main)
        Paneleft.setGeometry(300, 180, 750, 430)
        Paneleft.setStyleSheet("""
        QFrame {
            background-color: #F8F8F8;
            border: 2px solid #4FB12E;
            border-radius: 5px;
        }""")

        self.email_input = QLineEdit(Paneleft)
        self.email_input.setPlaceholderText("Email")
        self.email_input.setGeometry(46, 170, 250, 40)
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

        login_btn = QPushButton("Login", Paneleft)
        login_btn.setGeometry(180, 300, 110, 40)
        login_btn.setStyleSheet("""
            QPushButton {
                background-color: #4FB12E;
                color: #F8F8F8;
                font-weight: bold;
                font-size: 14px;
                border-radius: 10px;
                outline: none;
                border: 1px solid #4FB12E;
            }
            QPushButton:hover{background-color: #3A9E24;
            }     
        """)
        login_btn.clicked.connect(self.handled_login)  # pass method without parentheses

        cancel_btn = QPushButton("Cancel", self)
        cancel_btn.setGeometry(350,485, 40, 30)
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

        top_picture = QLabel(Paneleft)
        top_picture.setGeometry(340, 0, 420, 430)
        top_picture.setStyleSheet("border: none;")
        scaled_pixmap = QPixmap(r"C:\Users\cgmsyl\Downloads\top.jpg")
        top_picture.setPixmap(
            scaled_pixmap.scaled(410, 430, Qt.AspectRatioMode.IgnoreAspectRatio,
                                 Qt.TransformationMode.SmoothTransformation))


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = Admin_Login()
    window.show()
    sys.exit(app.exec())