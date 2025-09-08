import sys
import home, treatment, tridosha, signup, login
from PyQt5 import QtWidgets, QtGui, QtCore

class MainWindow(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()

        # title of the window
        self.setWindowTitle("HerbVeda")

        # icon 
        icon = QtGui.QIcon("icon.jpeg")
        self.setWindowIcon(icon)

        # centralWidget
        self.central_widget=QtWidgets.QStackedWidget()
        self.setCentralWidget(self.central_widget)

        # Background Image
        self.central_widget.setStyleSheet("background-image: url('greengrass.jpg'); border-radius: 10px;")

        # Adding Pages
        self.page1= home.HomeWidget()
        self.page2= treatment.TreatmentWidget()
        self.page3= tridosha.tridoshaWidget()
        self.page4= about()
        self.page5= signup.SignUpWidget()
        self.page6= login.LoginWidget()
        
        # Adding them in layout
        self.central_widget.addWidget(self.page1)
        self.central_widget.addWidget(self.page2)
        self.central_widget.addWidget(self.page3)
        self.central_widget.addWidget(self.page4)
        self.central_widget.addWidget(self.page5)
        self.central_widget.addWidget(self.page6)

        # Initially show the first page
        self.central_widget.setCurrentWidget(self.page1)

        # buttons to switch between pages - left side menu
        self.homebutton = Button("Home")
        self.homebutton.clicked.connect(lambda: self.show_page(self.page1))
        self.treatmentbutton = Button("Treatment")
        self.treatmentbutton.clicked.connect(lambda: self.show_page(self.page2))
        self.tridoshbutton = Button("Tridosh")
        self.tridoshbutton.clicked.connect(lambda: self.show_page(self.page3))
        self.about_button = Button("About")
        self.about_button.clicked.connect(lambda: self.show_page(self.page4))
        self.signupbutton = Button("Sign Up")
        self.signupbutton.clicked.connect(lambda: self.show_page(self.page5))
        self.loginbutton = Button("Log In")
        self.loginbutton.clicked.connect(lambda: self.show_page(self.page6))
        button_layout = QtWidgets.QVBoxLayout() # Vertical Layout
        button_layout.addSpacing(10)
        button_layout.addWidget(self.homebutton)
        button_layout.addSpacing(10)
        button_layout.addWidget(self.treatmentbutton)
        button_layout.addSpacing(10)
        button_layout.addWidget(self.tridoshbutton)
        button_layout.addSpacing(10)
        button_layout.addWidget(self.signupbutton)
        button_layout.addSpacing(10)
        button_layout.addWidget(self.loginbutton)
        button_layout.addSpacing(10)
        button_layout.addWidget(self.about_button)
        button_layout.addSpacing(10)
        button_container = QtWidgets.QWidget()
        button_container.setLayout(button_layout)

        button_style = (
            "QPushButton {"
            "    background: rgba(40, 255, 40, 0.4); /* Semi-transparent green background */"
            "    color: #FFFFFF; /* White text color */" 
            "    font-size: 20px;"
            "    font-family: 'Berlin Sans FB', sans-serif; /* Using Berlin Sans FB font */"
           "}"
            "QPushButton:hover {"
            "    background: rgba(40, 255, 40, 0.8); /* more opaque on hover */"
            "}"
        )

        self.homebutton.setStyleSheet(button_style)
        self.treatmentbutton.setStyleSheet(button_style)
        self.tridoshbutton.setStyleSheet(button_style)
        self.about_button.setStyleSheet(button_style)
        self.signupbutton.setStyleSheet(button_style)
        self.loginbutton.setStyleSheet(button_style)

        # Style for menu
        button_container.setStyleSheet("background-color: darkgreen;"
                                       "border: 2px solid green;"
                                       "border-radius: 10px;")

        # layout for the main window
        main_layout = QtWidgets.QHBoxLayout() # Horizontal layout
        main_layout.addWidget(button_container)  # left menu
        main_layout.addWidget(self.central_widget)  # Main screen 

        central_widget = QtWidgets.QWidget()
        central_widget.setLayout(main_layout)
        self.setCentralWidget(central_widget)

    def show_page(self, page):
        self.central_widget.setCurrentWidget(page)

    # Window size and position
    def move_to_center(self):
        screen_geometry = QtWidgets.QDesktopWidget().screenGeometry()
        x = (screen_geometry.width() - self.width()) // 2
        y = (screen_geometry.height() - self.height()) // 2
        self.move(x, y)

class Button(QtWidgets.QPushButton):
    def __init__(self, text):
        super().__init__(text)
        self.setFixedSize(100, 80)
        self.setStyleSheet("font-size: 25px;")

# About - All the reference links I've used to make this app
class about(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()
        layout = QtWidgets.QVBoxLayout()
        layout.addSpacing(20)
        
        heading_label = QtWidgets.QLabel("About")
        heading_label.setAlignment(QtCore.Qt.AlignCenter)
        font = QtGui.QFont("Berlin Sans FB")
        heading_label.setStyleSheet("font-size: 55px; font-weight: bold; color: darkgreen; background: transparent;")
        heading_label.setFont(font)
        layout.addWidget(heading_label)
        layout.addSpacing(50)

        # Content
        content_label = QtWidgets.QLabel("All the reference links I've used to make this app: <br><br>-> <a href='https://risakawamoto.com/how-to-create-a-powerful-ayurvedic-daily-routine/'>risakawomoto.com</a> <br>-> <a href='https://www.ayurvedacollege.com/blog/tridosha_science_ayurveda/'>ayurvedacollege.com</a> <br>-> <a href='https://www.google.co.in/'>google.co.in</a> <br>-> <a href='https://en.wikipedia.org/'>wikipedia.org</a> <br>-> <a href='https://www.indiatv.in/'>indiatv.in</a> <br>-> <a href='https://www.patanjaliayurved.net/'>patanjaliayurved.net</a>")
        
        content_label.setStyleSheet("font-size: 25px; color: rgb(0,70,0); background: transparent;")
        content_label.setFont(font)
        content_label.setAlignment(QtCore.Qt.AlignCenter) 
        layout.addWidget(content_label)
        layout.addStretch(1)
        layout.setContentsMargins(30,30,30,30)
        self.setLayout(layout)


if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    main_window = MainWindow()
    main_window.show()
    main_window.move_to_center()
    sys.exit(app.exec_())