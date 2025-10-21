import sys
from database import signup as db_signup
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QLabel, QLineEdit, QPushButton,
    QWidget, QFrame, QGraphicsBlurEffect
)
from PyQt6.QtGui import QPixmap
from PyQt6.QtCore import Qt


class signup_screen(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setGeometry(0, 1, 1800, 950)
        self.internal_info()

    def handle_signup(self):
        full_name = self.FullName.text().strip()
        email = self.Email.text().strip()
        password = self.password.text().strip()

        if not full_name or not email or not password:
            self.feedback_label.setText("Please fill in all fields.")
            return

        try:
            db_signup(full_name, email, password)
            self.feedback_label.setText("Signup successful! You can now log in.")
        except Exception as e:
            self.feedback_label.setText(f"Error: {str(e)}")

    def open_login(self):
        from login_screen import loginMain  # local import to avoid circular import
        self.login_window = loginMain()
        self.login_window.show()
        self.close()

    def internal_info(self):
        main = QWidget(self)
        self.setCentralWidget(main)

        center = QFrame(main)
        center.setGeometry(0, 1, 1800, 950)
        center.setStyleSheet("QFrame { background-color: #A8D5BA; }")
        blur_effect = QGraphicsBlurEffect()
        blur_effect.setBlurRadius(30)
        center.setGraphicsEffect(blur_effect)

        Pane = QFrame(main)
        Pane.setGeometry(300, 180, 750, 430)
        Pane.setStyleSheet("""
        QFrame {
            background-color: #F8F8F8;
            border: 1px solid #4FB12E;
            border-radius: 5px;
        }""")


        # FullName field
        self.FullName = QLineEdit(Pane)
        self.FullName.setPlaceholderText("Full Name")
        self.FullName.setGeometry(46, 148, 250, 40)
        self.FullName.setStyleSheet("""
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

        # Email field
        self.Email = QLineEdit(Pane)
        self.Email.setPlaceholderText("Email")
        self.Email.setGeometry(46, 200, 250, 40)
        self.Email.setStyleSheet("""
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
        self.password = QLineEdit(Pane)
        self.password.setPlaceholderText("Password")
        self.password.setEchoMode(QLineEdit.EchoMode.Password)
        self.password.setGeometry(46, 250, 250, 40)
        self.password.setStyleSheet("""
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

        # Signup button
        signup_btn = QPushButton("Sign Up", Pane)
        signup_btn.setGeometry(134, 320, 90, 40)
        signup_btn.setStyleSheet("""
            QPushButton {
                background-color: #4FB12E;
                color: #FFFFFF;
                font-weight: bold;
                font-size: 14px;
                border-radius: 10px;
            }
            QPushButton:hover{background-color: #66BB6A;}
            QPushButton:pressed{background-color: #4B2F57;}
        """)
        self.feedback_label = QLabel("", Pane)
        self.feedback_label.setGeometry(46, 370, 250, 20)
        self.feedback_label.setStyleSheet("color: red; font: 11px Arial; border: none;")

        signup_btn.clicked.connect(self.handle_signup)
        # "Already have an account?" label
        context_label = QLabel("Already have an account?", Pane)
        context_label.setGeometry(50, 390, 200, 20)
        context_label.setStyleSheet("color: #4B2F57; font: 12px Arial; border: none;")

        # Clickable "Log in here." link
        link_label = QLabel('<a href="#">Log in here.</a>', Pane)
        link_label.setGeometry(200, 390, 100, 20)
        link_label.setStyleSheet("""
            QLabel {
                color: #7E57C2;
                font: 12px Arial;
                border: none;
                background: transparent;
            }""")
        link_label.setTextInteractionFlags(Qt.TextInteractionFlag.TextBrowserInteraction)
        link_label.setOpenExternalLinks(False)
        link_label.setCursor(Qt.CursorShape.PointingHandCursor)
        link_label.linkActivated.connect(self.open_login)

        # Right image
        top_picture = QLabel(Pane)
        top_picture.setGeometry(340, 0, 420, 430)
        top_picture.setStyleSheet("border: none;")
        scaled_pixmap = QPixmap(r"C:\Users\cgmsyl\Downloads\top.jpg")
        top_picture.setPixmap(
            scaled_pixmap.scaled(410, 430, Qt.AspectRatioMode.IgnoreAspectRatio,
                                 Qt.TransformationMode.SmoothTransformation))


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = signup_screen()
    window.show()
    sys.exit(app.exec())