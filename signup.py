import sys
from PyQt5 import QtWidgets, QtCore
import mysql.connector

class SignUpWidget(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()

        self.init_ui()

        # Connect to the database
        self.db_connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="vk@mysql6",
            database="test"
        )
        self.db_cursor = self.db_connection.cursor()

    def init_ui(self):
        layout = QtWidgets.QVBoxLayout()

        # Create a function to create input fields with descriptive labels
        def create_labeled_input(label_text, placeholder_text=""):
            label = QtWidgets.QLabel(label_text)
            input_field = QtWidgets.QLineEdit()
            input_field.setPlaceholderText(placeholder_text)
            input_field.setStyleSheet("background: transparent; border: 2px solid darkgreen; border-radius: 7px;")
            return label, input_field

        # title label
        topic_label = QtWidgets.QLabel("Sign Up")
        topic_label.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        topic_label.setStyleSheet("font-size: 50px; font-weight: bold; color: darkgreen; background: transparent;")
        layout.addWidget(topic_label)
        layout.addSpacing(50)

        # Name Input Fields (First Name and Last Name)
        self.first_name_label, self.first_name_input = create_labeled_input("First Name:", "Enter First Name")
        self.last_name_label, self.last_name_input = create_labeled_input("Last Name:", "Enter Last Name")
        self.setStyleSheet("font-size: 20px; color: rgb(0,70,0); background: transparent;")

        name_layout = QtWidgets.QHBoxLayout()
        name_layout.addWidget(self.first_name_label)
        name_layout.addWidget(self.first_name_input)
        name_layout.addWidget(self.last_name_label)
        name_layout.addWidget(self.last_name_input)

        # Add the labels and input fields to the layout
        layout.addLayout(name_layout)

        # Email and Password Input Fields
        email_label, self.email_input = create_labeled_input("Email:", "Enter Email")
        password_label, self.password_input = create_labeled_input("Password:", "Enter Password")
        self.password_input.setEchoMode(QtWidgets.QLineEdit.Password)

        # Add the labels and input fields to the layout
        layout.addWidget(email_label)
        layout.addWidget(self.email_input)
        layout.addWidget(password_label)
        layout.addWidget(self.password_input)

        # Sign Up Button
        signup_button = QtWidgets.QPushButton("Sign Up")
        signup_button.clicked.connect(self.signup)
        layout.addSpacing(20)
        layout.addWidget(signup_button)
        button_style = (
            "QPushButton {"
            "    background: rgba(40, 190, 40, 0.6); /* Semi-transparent green background */"
            "    color: #FFFFFF; /* White text color */" 
            "    font-size: 35px;"
            "    font-family: 'Berlin Sans FB', sans-serif; /* Using Berlin Sans FB font */"
           "}"
            "QPushButton:hover {"
            "    background: rgba(40, 190, 40, 1); /* more opaque on hover */"
            "}"
        )
        signup_button.setStyleSheet(button_style)
        
        layout.setContentsMargins(200,30,200,300)

        self.setLayout(layout)

    def signup(self):
        # the user input from the input fields
        first_name = self.first_name_label.text()
        last_name = self.last_name_label.text()
        email = self.email_input.text()
        password = self.password_input.text()

        # Checking if any of the fields are empty
        if not first_name or not last_name or not email or not password:
            QtWidgets.QMessageBox.warning(self, "Error", "All fields are required")
            return

        # Query the database to check if the email already exists
        try:
            self.db_cursor.execute("SELECT * FROM users WHERE email = %s;", (email,))
            result = self.db_cursor.fetchone()
        except mysql.connector.Error as err:
            print("Error: {}".format(err))


        if result:
            # Email already exists
            QtWidgets.QMessageBox.warning(self, "Error", "Email already registered")
        else:
            self.name= self.first_name_input.text()+" "+self.last_name_input.text()
            # Email does not exist, insert the new user into the database
            insert_query = "INSERT INTO users (email, name, password) VALUES (%s, %s, %s);"
            self.db_cursor.execute(insert_query, (email, self.name, password))
            self.db_connection.commit()
            QtWidgets.QMessageBox.information(self, "Success", "Signed Up!")


if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    window = SignUpWidget()
    window.setWindowTitle("Sign Up")
    window.show()
    sys.exit(app.exec_())
